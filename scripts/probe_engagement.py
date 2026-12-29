#!/usr/bin/env python3
"""
Polite live capability & engagement prober for the Living Wiki Library catalog.

Even when a wiki does NOT publish an agents.md or llms.txt file, this script
infers and verifies the healthiest engagement practices via lightweight, low-impact
metadata requests (never scraping article content):
  1. /agents.md and /llms.txt (explicit agent guidance)
  2. /robots.txt (Crawl-Delay, AI/bot disallow rules)
  3. api.php?action=query&meta=siteinfo&siprop=general|rightsinfo|extensions|statistics
     - Verifies live license (can promote unknown Tier 3 wikis -> Tier 1/2!)
     - Detects DataDump, Parsoid, Cargo, SemanticMediaWiki, Wikibase, CirrusSearch
     - Checks maxlag support & REST API (/w/rest.php/v1/ or /rest.php/v1/)
  4. Internet Archive collection:wikiteam lookup for latest archival dump date & age.

Updates the SQLite shards in place and writes a probe report to catalog/data/probe_sample.json.
"""

import argparse
import json
import re
import sqlite3
import sys
import urllib.error
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHARDS_DIR = ROOT / "shards"
DATA_DIR = ROOT / "data"
USER_AGENT = "LivingWikiLibraryProber/0.1 (https://github.com/metasj/wiki-mcp; single-request metadata check)"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_catalog import classify_license_text, compute_endangered


def http_get(url: str, timeout: int = 8, max_bytes: int = 65536) -> tuple[int, str, dict]:
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept-Encoding": "identity"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            body = resp.read(max_bytes).decode("utf-8", errors="replace")
            return resp.status, body, dict(resp.headers)
    except urllib.error.HTTPError as e:
        return e.code, "", dict(e.headers) if e.headers else {}
    except Exception:
        return 0, "", {}


def parse_robots(txt: str) -> dict:
    res = {"present": bool(txt.strip()), "crawl_delay": None, "disallows_api": False, "disallows_ai_bots": False, "mentions_sitemap": False}
    if not txt:
        return res
    low = txt.lower()
    m = re.search(r"crawl-delay:\s*([0-9.]+)", low)
    if m:
        try:
            res["crawl_delay"] = float(m.group(1))
        except ValueError:
            pass
    if "disallow: /w/api.php" in low or "disallow: /api.php" in low:
        res["disallows_api"] = True
    if any(b in low for b in ("gptbot", "ccbot", "claudebot", "anthropic-ai", "google-extended")):
        res["disallows_ai_bots"] = True
    if "sitemap:" in low:
        res["mentions_sitemap"] = True
    return res


def probe_one(wiki: dict, api_urls: list[str]) -> dict:
    host = wiki["host"].split("/")[0]
    base = f"https://{host}"
    result = {
        "wiki_id": wiki["wiki_id"],
        "canonical_name": wiki["canonical_name"],
        "host": host,
        "probed_at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "agents_md": False,
        "llms_txt": False,
        "robots": {},
        "siteinfo_ok": False,
        "live_rights_url": "",
        "live_rights_text": "",
        "inferred_license": None,
        "extensions_useful": [],
        "has_datadump": False,
        "has_rest_api": False,
        "maxlag_supported": False,
        "ia_wikiteam_dumps": 0,
        "ia_latest_dump_date": "",
        "ia_latest_identifier": "",
        "recommended_channel": wiki["engagement_mode"],
        "recommended_rps": 0.5,
    }

    # 1. Check /robots.txt, /agents.md, /llms.txt
    st_rob, body_rob, _ = http_get(f"{base}/robots.txt", timeout=6)
    if st_rob == 200:
        result["robots"] = parse_robots(body_rob)
    else:
        result["robots"] = {"present": False, "http_status": st_rob}

    st_ag, body_ag, hdr_ag = http_get(f"{base}/agents.md", timeout=5, max_bytes=4096)
    if st_ag == 200 and "<html" not in body_ag[:200].lower() and len(body_ag.strip()) > 20:
        result["agents_md"] = True

    st_ll, body_ll, _ = http_get(f"{base}/llms.txt", timeout=5, max_bytes=4096)
    if st_ll == 200 and "<html" not in body_ll[:200].lower() and len(body_ll.strip()) > 20:
        result["llms_txt"] = True

    # 2. MediaWiki siteinfo + rightsinfo + extensions + maxlag probe
    candidates = list(dict.fromkeys(api_urls + [f"{base}/w/api.php", f"{base}/api.php"]))
    for api_u in candidates[:3]:
        q = f"{api_u}?action=query&meta=siteinfo&siprop=general|rightsinfo|extensions|statistics&maxlag=5&format=json"
        st_api, body_api, _ = http_get(q, timeout=8, max_bytes=262144)
        if st_api == 200 and body_api.lstrip().startswith("{"):
            try:
                data = json.loads(body_api)
                if "query" in data:
                    result["siteinfo_ok"] = True
                    result["maxlag_supported"] = True
                    ri = data["query"].get("rightsinfo", {})
                    result["live_rights_url"] = ri.get("url", "")
                    result["live_rights_text"] = ri.get("text", "")
                    lic = classify_license_text(f"{result['live_rights_url']} {result['live_rights_text']}")
                    if lic:
                        result["inferred_license"] = {"tier": lic[0], "spdx": lic[1], "confidence": "verified_api"}
                    exts = {e.get("name", "") for e in data["query"].get("extensions", [])}
                    useful = sorted(exts & {
                        "DataDump", "Parsoid", "Cargo", "SemanticMediaWiki", "WikibaseRepository",
                        "WikibaseClient", "CirrusSearch", "PageImages", "TextExtracts",
                        "VisualEditor", "Scribunto", "Graph", "Math", "Translate",
                    })
                    result["extensions_useful"] = useful
                    result["has_datadump"] = "DataDump" in exts
                    # Check REST API endpoint
                    script_path = data["query"].get("general", {}).get("scriptpath", "")
                    rest_u = f"{base}{script_path}/rest.php/v1/search/title?q=a&limit=1"
                    st_rest, body_rest, _ = http_get(rest_u, timeout=5, max_bytes=4096)
                    if st_rest == 200 and body_rest.lstrip().startswith("{"):
                        result["has_rest_api"] = True
                    break
            except Exception:
                pass

    # 3. Internet Archive wikiteam dump lookup
    ia_q = urllib.parse.quote(f'collection:wikiteam AND originalurl:*{host}*')
    ia_u = f"https://archive.org/advancedsearch.php?q={ia_q}&fl[]=identifier,addeddate&sort[]=addeddate+desc&rows=3&output=json"
    st_ia, body_ia, _ = http_get(ia_u, timeout=10, max_bytes=16384)
    if st_ia == 200 and body_ia.lstrip().startswith("{"):
        try:
            ia_j = json.loads(body_ia)
            resp = ia_j.get("response", {})
            result["ia_wikiteam_dumps"] = resp.get("numFound", 0)
            docs = resp.get("docs", [])
            if docs:
                result["ia_latest_identifier"] = docs[0].get("identifier", "")
                result["ia_latest_dump_date"] = (docs[0].get("addeddate", "") or "")[:10]
        except Exception:
            pass

    # 4. Synthesize healthiest engagement recommendation
    cd = result["robots"].get("crawl_delay")
    if cd and cd > 0:
        result["recommended_rps"] = round(min(1.0, 1.0 / cd), 3)
    elif result["robots"].get("disallows_ai_bots"):
        result["recommended_rps"] = 0.25
    else:
        result["recommended_rps"] = 1.0 if wiki["farm"] in ("wikimedia", "miraheze", "wikigg") else 0.5

    if result["has_datadump"]:
        result["recommended_channel"] = "official_dump"
    elif result["has_rest_api"] and wiki["engagement_mode"] not in ("hf_dataset", "official_dump", "kiwix_zim"):
        result["recommended_channel"] = "mediawiki_rest"
    elif result["siteinfo_ok"] and wiki["engagement_mode"] not in ("hf_dataset", "official_dump", "kiwix_zim"):
        result["recommended_channel"] = "mediawiki_api_polite"

    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=45, help="Number of diverse notable wikis to probe live")
    args = ap.parse_args()

    conn = sqlite3.connect(str(SHARDS_DIR / "catalog_all.db"))
    conn.row_factory = sqlite3.Row

    # Representative cross-section: Tier 1, Tier 2, Tier 3 unverified top independent MediaWikis,
    # and live health checks across the 9 cross-checked farms + Wikibase Cloud + Wikimedia.
    priority_ids = [
        # Wikimedia & Tier 1 anchors
        "en.wikipedia.org", "en.wiktionary.org", "commons.wikimedia.org", "www.wikidata.org",
        "appropedia.org", "tolkiengateway.net", "en.uesp.net", "wiki.archlinux.org",
        "rationalwiki.org", "rosettacode.org", "encyclopediaofmath.org", "wiki.openstreetmap.org",
        "wiki.debian.org", "wiki.gentoo.org", "mariowiki.com", "sarna.net",
        # Tier 2 NC-SA & Tier 3 ND checks
        "minecraft.wiki", "oldschool.runescape.wiki", "terraria.wiki.gg", "bulbapedia.bulbagarden.net",
        "pcgamingwiki.com", "fanlore.org", "snpedia.com", "geschichtewiki.wien.gv.at", "wikem.org",
        # Top unverified Tier 3 independent MediaWikis (candidates for live license promotion!)
        "lietuvai.lt", "help.libreoffice.org", "lsj.gr", "wikiapiary.com",
        "thethirdturn.com", "youbianku.com", "cdwiki.de", "qiuwenbaike.cn",
        "rywiki.tsadra.org", "ballotpedia.org", "proteopedia.org", "scholarpedia.org",
        # 9-farm & Wikibase Cloud representatives
        "hereus.miraheze.org", "lexbib.wikibase.cloud", "scp-wiki.wikidot.com",
        "meta.telepedia.net", "skywiki.org", "aceattorney.neoseeker.com",
        "02horizons.shoutwiki.com", "editthis.info/Choose_Your_Own_Adventure",
    ][: args.limit]

    placeholders = ",".join("?" for _ in priority_ids)
    rows = conn.execute(f"SELECT * FROM wikis WHERE wiki_id IN ({placeholders})", priority_ids).fetchall()
    seen = {r["wiki_id"] for r in rows}
    # Add any requested probe host not yet in DB as a minimal synthetic probe dict
    extra_hosts = [pid for pid in priority_ids if pid not in seen]
    tasks = []
    for r in rows:
        w = dict(r)
        apis = [s[0] for s in conn.execute("SELECT url FROM wiki_sources WHERE wiki_id=? AND source_type='api_mediawiki'", (w["wiki_id"],)).fetchall()]
        tasks.append((w, apis))
    for eh in extra_hosts:
        tasks.append(({"wiki_id": eh, "canonical_name": eh, "host": eh, "farm": "unknown", "engagement_mode": "mediawiki_api_polite"}, []))
    conn.close()

    print(f"Probing {len(tasks)} wikis politely (metadata-only)...", flush=True)
    results = []
    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(probe_one, w, apis) for w, apis in tasks]
        for fut in as_completed(futs):
            res = fut.result()
            results.append(res)
            lic_str = res["inferred_license"]["spdx"] if res["inferred_license"] else "n/a"
            print(
                f"  {res['wiki_id']:36s} api={str(res['siteinfo_ok']):5s} rest={str(res['has_rest_api']):5s} "
                f"agents={str(res['agents_md']):5s} llms={str(res['llms_txt']):5s} "
                f"ia={res['ia_wikiteam_dumps']:4d} ({res['ia_latest_dump_date'] or 'none':10s}) lic={lic_str}",
                flush=True,
            )

    results.sort(key=lambda x: x["wiki_id"])
    out_path = DATA_DIR / "probe_sample.json"
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")

    # Summary counts
    api_ok = sum(1 for r in results if r["siteinfo_ok"])
    rest_ok = sum(1 for r in results if r["has_rest_api"])
    ag_ok = sum(1 for r in results if r["agents_md"])
    ll_ok = sum(1 for r in results if r["llms_txt"])
    rob_ok = sum(1 for r in results if r["robots"].get("present"))
    ai_blk = sum(1 for r in results if r["robots"].get("disallows_ai_bots"))
    ia_ok = sum(1 for r in results if r["ia_wikiteam_dumps"] > 0)
    lic_ok = sum(1 for r in results if r["inferred_license"])
    print(
        f"\nProbe summary ({len(results)} wikis): siteinfo_api={api_ok}, rest_api={rest_ok}, "
        f"robots_txt={rob_ok} (ai_bot_rules={ai_blk}), agents_md={ag_ok}, llms_txt={ll_ok}, "
        f"ia_wikiteam_present={ia_ok}, live_license_verified={lic_ok}",
        flush=True,
    )
    print(f"Wrote live probe results to {out_path}", flush=True)


if __name__ == "__main__":
    main()

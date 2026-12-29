#!/usr/bin/env python3
"""
Light ShoutWiki siteinfo & license sweep (archive-first IA siteinfo.json + polite live sample).

Checks:
  1. Archive-only pass: fetches `*-siteinfo.json` from Internet Archive `collection:wikiteam`
     ShoutWiki items (zero load on live ShoutWiki servers).
  2. Polite live pass: samples distinct active ShoutWiki subdomains from `catalog_all.db`
     with a single sequential worker and polite pacing (1.5s delay between live requests),
     querying `action=query&meta=siteinfo&siprop=general|statistics|rightsinfo`.

Outputs JSON report to `catalog/data/shoutwiki_siteinfo_sweep.json`.
"""

import argparse
import concurrent.futures
import json
import sqlite3
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_catalog import classify_license_text  # noqa: E402

UA = "LivingWikiLibraryCatalog/0.1 (https://github.com/metasj/wiki-mcp; polite license sweep)"


def http_get_json(url: str, timeout: int = 15) -> tuple[int, dict | None, str]:
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            body = r.read().decode("utf-8", errors="replace")
            return r.status, json.loads(body), ""
    except urllib.error.HTTPError as e:
        return e.code, None, f"HTTP {e.code}"
    except Exception as e:
        return 0, None, str(e)[:120]


def parse_siteinfo_payload(data: dict) -> dict:
    q = data.get("query", data)
    gen = q.get("general", {}) or {}
    rights = q.get("rightsinfo", {}) or {}
    stats = q.get("statistics", {}) or {}
    rtext = rights.get("text") or ""
    rurl = rights.get("url") or ""
    combined = f"{rtext} {rurl}".strip()
    cls = classify_license_text(combined)
    return {
        "sitename": gen.get("sitename") or "",
        "lang": gen.get("lang") or "",
        "generator": gen.get("generator") or "",
        "server": gen.get("server") or gen.get("base") or "",
        "rights_text": rtext,
        "rights_url": rurl,
        "classified": {"tier": cls[0], "spdx": cls[1]} if cls else None,
        "articles": stats.get("articles", 0),
        "pages": stats.get("pages", 0),
        "edits": stats.get("edits", 0),
        "images": stats.get("images", 0),
    }


def sweep_ia_siteinfo(limit: int = 120) -> list[dict]:
    """Pull *-siteinfo.json directly from IA collection:wikiteam ShoutWiki items (zero live load)."""
    q = "collection:wikiteam AND identifier:wiki-*.shoutwiki.com*"
    url = (
        f"https://archive.org/advancedsearch.php?q={urllib.parse.quote(q)}"
        f"&fl[]=identifier,date,item_size&sort[]=date+desc&rows={limit * 2}&output=json"
    )
    st, data, err = http_get_json(url, timeout=25)
    if not data:
        print(f"IA search failed: {st} {err}", file=sys.stderr)
        return []

    # Deduplicate by shoutwiki host (keep newest snapshot per wiki)
    by_host: dict[str, dict] = {}
    for doc in data.get("response", {}).get("docs", []):
        iid = doc.get("identifier", "")
        # wiki-<host>_w-<date> or wiki-<host>-<date>
        m = iid.lower()
        if ".shoutwiki.com" not in m:
            continue
        host = m.split("wiki-", 1)[-1].split(".shoutwiki.com", 1)[0] + ".shoutwiki.com"
        if host not in by_host:
            by_host[host] = doc
        if len(by_host) >= limit:
            break

    print(f"Found {len(by_host)} unique ShoutWiki hosts on IA; fetching *-siteinfo.json...", flush=True)

    def fetch_one(item):
        host, doc = item
        iid = doc["identifier"]
        _, meta, err1 = http_get_json(f"https://archive.org/metadata/{iid}/files", timeout=15)
        if not meta or "result" not in meta:
            return {"host": host, "source": "ia_siteinfo", "ia_identifier": iid, "ok": False, "error": err1 or "no metadata"}
        si_files = [f["name"] for f in meta["result"] if f["name"].endswith("siteinfo.json")]
        if not si_files:
            return {"host": host, "source": "ia_siteinfo", "ia_identifier": iid, "ok": False, "error": "no siteinfo.json in item"}
        si_url = f"https://archive.org/download/{iid}/{urllib.parse.quote(si_files[0])}"
        st2, si_data, err2 = http_get_json(si_url, timeout=20)
        if not si_data:
            return {"host": host, "source": "ia_siteinfo", "ia_identifier": iid, "ok": False, "error": err2 or f"HTTP {st2}"}
        parsed = parse_siteinfo_payload(si_data)
        return {
            "host": host,
            "source": "ia_siteinfo",
            "ia_identifier": iid,
            "ia_date": (doc.get("date") or "")[:10],
            "ok": True,
            **parsed,
        }

    results = []
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(fetch_one, list(by_host.items())):
            results.append(res)
    return results


def sweep_live_shoutwiki(db_path: Path, exclude_hosts: set[str], limit: int = 25, delay_s: float = 1.5) -> list[dict]:
    """Politely sample live ShoutWiki subdomains sequentially with explicit pacing."""
    con = sqlite3.connect(str(db_path))
    rows = con.execute(
        "SELECT host FROM wikis WHERE lower(farm)='shoutwiki' AND host LIKE '%.shoutwiki.com' ORDER BY host"
    ).fetchall()
    con.close()
    all_hosts = [r[0] for r in rows if r[0] not in exclude_hosts]
    # Stride evenly across alphabet for unbiased sample
    step = max(1, len(all_hosts) // max(limit, 1))
    sample = all_hosts[::step][:limit]
    print(f"Running polite live siteinfo sweep on {len(sample)} ShoutWiki subdomains (delay={delay_s}s)...", flush=True)

    results = []
    for i, host in enumerate(sample):
        if i > 0:
            time.sleep(delay_s)
        # Try /w/api.php first (ShoutWiki standard)
        url = f"https://{host}/w/api.php?action=query&meta=siteinfo&siprop=general|statistics|rightsinfo&format=json"
        st, data, err = http_get_json(url, timeout=12)
        if not data or "query" not in data:
            # Fallback to http or /api.php
            url2 = f"http://{host}/w/api.php?action=query&meta=siteinfo&siprop=general|statistics|rightsinfo&format=json"
            st, data, err = http_get_json(url2, timeout=12)
        if data and "query" in data:
            parsed = parse_siteinfo_payload(data)
            results.append({"host": host, "source": "live_siteinfo", "http_status": st, "ok": True, **parsed})
        else:
            results.append({"host": host, "source": "live_siteinfo", "http_status": st, "ok": False, "error": err})
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ia-limit", type=int, default=120)
    ap.add_argument("--live-limit", type=int, default=25)
    ap.add_argument("--live-delay", type=float, default=1.5)
    ap.add_argument("--db", default="catalog/shards/catalog_all.db")
    ap.add_argument("--out", default="catalog/data/shoutwiki_siteinfo_sweep.json")
    args = ap.parse_args()

    ia_res = sweep_ia_siteinfo(limit=args.ia_limit)
    ia_hosts = {r["host"] for r in ia_res}
    live_res = sweep_live_shoutwiki(Path(args.db), ia_hosts, limit=args.live_limit, delay_s=args.live_delay)

    combined = ia_res + live_res
    ok_rows = [r for r in combined if r.get("ok")]

    tier_counts = Counter()
    spdx_counts = Counter()
    raw_rights = Counter()
    lang_counts = Counter()
    for r in ok_rows:
        cls = r.get("classified")
        if cls:
            tier_counts[f"tier{cls['tier']}"] += 1
            spdx_counts[cls["spdx"]] += 1
        else:
            tier_counts["unclassified"] += 1
            spdx_counts["Unclassified"] += 1
        raw_rights[(r.get("rights_text") or r.get("rights_url") or "(empty)")[:80]] += 1
        lang_counts[r.get("lang") or "unknown"] += 1

    summary = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "ia_attempted": len(ia_res),
        "ia_ok": sum(1 for r in ia_res if r.get("ok")),
        "live_attempted": len(live_res),
        "live_ok": sum(1 for r in live_res if r.get("ok")),
        "total_verified": len(ok_rows),
        "tier_breakdown": dict(tier_counts.most_common()),
        "spdx_breakdown": dict(spdx_counts.most_common()),
        "top_raw_rights": dict(raw_rights.most_common(15)),
        "top_languages": dict(lang_counts.most_common(10)),
        "non_tier1_hosts": [
            {
                "host": r["host"],
                "tier": r["classified"]["tier"],
                "spdx": r["classified"]["spdx"],
                "rights_text": r.get("rights_text", ""),
                "rights_url": r.get("rights_url", ""),
                "articles": r.get("articles", 0),
                "source": r["source"],
            }
            for r in ok_rows
            if r.get("classified") and r["classified"]["tier"] != 1
        ],
    }

    report = {"summary": summary, "results": combined}
    Path(args.out).write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    print("\n=== SHOUTWIKI SITEINFO SWEEP SUMMARY ===")
    print(json.dumps(summary, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Fast, cheap, deterministic first-pass Risk + Noise evaluator for wiki-catalog.

Assigns every cataloged wiki a composite `risk_noise_score` (0..100), explicit signal tags,
and a `default_listed` flag (`1` = shown in default searches/exports; `0` = suppressed into
the deduplication longlist without linking or mirroring).

Six additive signal dimensions (capped at 100):
  1. Small / empty wiki
  2. Stale wiki old enough to acquire spam
  3. Indicators of spam (keywords, page/user ratio anomalies, test/gibberish slugs)
  4. Few / zero editors & unmoderated status
  5. Malware / domain-hijack / parking risk (dead farms, failed HTTP/SSL, high-abuse TLDs)
  6. Low-quality / auto-generated / superseded duplicate content
"""

import re

EVAL_VERSION = "risk_noise_eval_v0.1.0"
SUPPRESS_THRESHOLD = 55

# Fast compiled regexes (zero network / zero LLM cost)
SPAM_KEYWORD_RE = re.compile(
    r"(?:^|[\W_])("
    r"casino|poker|slot88|slots?|gacor|togel|sbobet|judi|betting|sportsbook|"
    r"viagra|cialis|levitra|pharmacy|pharma|steroids?|"
    r"porn|xxx|hentai-?cam|sex-?cam|escort|adult-?dating|"
    r"payday-?loan|quick-?loan|forex-?signal|binary-?options|"
    r"crypto-?hack|bitcoin-?free|airdrop-?claim|nft-?mint|"
    r"crack-?download|keygen|warez|hack-?tool|cheat-?generator|"
    r"buy-?cheap|essay-?writing|seo-?backlink|link-?farm|"
    r"reverse-?phone|caller-?id-?lookup|phone-?lookup|zip-?code-?lookup"
    r")(?:$|[\W_])",
    re.I,
)

TEST_OR_GIBBERISH_HOST_RE = re.compile(
    r"^(?:test\d*|testing\d*|sandbox\d*|mywiki\d*|temp\d*|asdf\w*|qwerty\w*|spam\w*|delete\w*|\d{5,}|[a-z0-9]{22,})\.",
    re.I,
)

HIGH_ABUSE_TLDS = (
    ".tk", ".ml", ".ga", ".cf", ".gq", ".top", ".xyz", ".click", ".loan",
    ".win", ".bid", ".buzz", ".work", ".gq", ".icu", ".vip", ".wang",
)

RAW_IP_RE = re.compile(r"^\d{1,3}(?:\.\d{1,3}){3}(?::\d+)?$")

DEFUNCT_OR_PARKED_FARMS = {"skywiki", "wiki-site", "wikkii"}
LEGACY_SPAM_PRONE_FARMS = {"editthis", "wikkii", "wiki-site", "skywiki"}
CURATED_NON_MW_PROJECTS = {
    "wikipedia", "wikimedia", "openstreetmap.org", "musicbrainz.org",
    "openlibrary.org", "stackexchange.com", "github.com/wikis",
    "openverse.org", "nccommons.org", "inaturalist.org", "discogs.com",
    "tvtropes.org", "namu.wiki", "wikihow.com", "wikimapia.org",
    "scp-wiki.wikidot.com", "ncatlab.org", "wiki.c2.com",
}


def _parse_mw_ver(gen: str) -> tuple[int, int] | None:
    m = re.search(r"MediaWiki\s+(\d+)\.(\d+)", gen or "")
    if m:
        return int(m.group(1)), int(m.group(2))
    return None


def evaluate_risk_noise(entry: dict) -> tuple[int, str, list[str], int]:
    """
    Evaluate a single wiki dict in O(1) time.
    Returns: (score: 0..100, level: str, signals: list[str], default_listed: 0|1)
    """
    score = 0
    signals: list[str] = []

    wid = (entry.get("wiki_id") or "").lower()
    host = (entry.get("host") or "").lower()
    name = entry.get("canonical_name") or ""
    topic = entry.get("topic") or ""
    url = (entry.get("canonical_url") or "").lower()
    farm = (entry.get("farm") or "independent").lower()
    kind = (entry.get("project_kind") or "wiki").lower()
    gen = entry.get("engine_version") or ""
    good = int(entry.get("good_pages") or 0)
    total = int(entry.get("total_pages") or 0)
    edits = int(entry.get("edits") or 0)
    users = int(entry.get("users_count") or 0)
    active = int(entry.get("active_users") or 0)
    admins = int(entry.get("admins_count") or 0)
    stub_ratio = float(entry.get("stub_ratio") or 0.0)
    http_status = int(entry.get("http_status") or 0)
    superseded = bool(entry.get("superseded_by"))

    is_curated_non_mw = wid in CURATED_NON_MW_PROJECTS or kind in (
        "media_wiki", "collaborative_db", "qa_corpus", "encyclopedia", "code_wiki_farm", "knowledge_graph"
    )
    has_stats = (good > 0 or total > 0 or edits > 0 or users > 0)

    # ------------------------------------------------------------------
    # 1. Small / empty wiki (0..30)
    # ------------------------------------------------------------------
    if not is_curated_non_mw:
        if has_stats and good == 0 and total <= 5:
            score += 30
            signals.append("small:empty_wiki")
        elif has_stats and good == 0:
            score += 26
            signals.append("small:zero_good_pages")
        elif has_stats and good < 10:
            score += 20
            signals.append("small:micro_lt_10_pages")
        elif has_stats and good < 50:
            score += 10
            signals.append("small:tiny_lt_50_pages")
        elif not has_stats and farm in ("shoutwiki", "wikkii", "wiki-site", "wikidot", "telepedia", "skywiki", "independent"):
            score += 14
            signals.append("small:unpolled_farm_stub")

    # ------------------------------------------------------------------
    # 2. Stale wiki old enough to acquire spam (0..22)
    # ------------------------------------------------------------------
    mw_v = _parse_mw_ver(gen)
    if mw_v is not None:
        if mw_v <= (1, 27):
            score += 22
            signals.append(f"stale:eol_mw_{mw_v[0]}.{mw_v[1]}_spam_window")
        elif mw_v <= (1, 35) and active == 0:
            score += 12
            signals.append(f"stale:aging_mw_{mw_v[0]}.{mw_v[1]}_inactive")
    if farm in LEGACY_SPAM_PRONE_FARMS:
        score += 15
        signals.append(f"stale:legacy_spam_prone_farm_{farm}")

    # ------------------------------------------------------------------
    # 3. Indicators of spam (0..35+)
    # ------------------------------------------------------------------
    text_blob = f"{host} {name} {topic}"
    if SPAM_KEYWORD_RE.search(text_blob):
        score += 35
        signals.append("spam:keyword_match")
    if TEST_OR_GIBBERISH_HOST_RE.search(host):
        score += 20
        signals.append("spam:test_or_gibberish_slug")
    if total >= 200 and good > 0 and (total / good) > 25.0 and kind == "wiki" and farm != "wikimedia":
        score += 22
        signals.append("spam:extreme_non_article_page_ratio")
    if users >= 5000 and good < 50 and farm not in ("wikimedia", "fandom", "miraheze"):
        score += 25
        signals.append("spam:bot_account_farm_ratio")
    if edits >= 500 and good <= 5 and not is_curated_non_mw:
        score += 18
        signals.append("spam:high_edits_near_zero_articles")

    # ------------------------------------------------------------------
    # 4. Few / zero editors & unmoderated status (0..18)
    # ------------------------------------------------------------------
    if not is_curated_non_mw and kind != "wikibase":
        if has_stats and active == 0:
            score += 14
            signals.append("editors:zero_active")
        elif has_stats and active <= 2 and good < 200:
            score += 6
            signals.append("editors:very_few_active")
        if users >= 50 and admins == 0:
            score += 6
            signals.append("editors:zero_admins_unmoderated")

    # ------------------------------------------------------------------
    # 5. Malware / domain-hijack / parking risk (0..35+)
    # ------------------------------------------------------------------
    if farm in DEFUNCT_OR_PARKED_FARMS:
        score += 28
        signals.append(f"malware_risk:defunct_or_parked_farm_{farm}")
    if http_status in (404, 410) or http_status >= 500:
        if farm == "independent" or farm in LEGACY_SPAM_PRONE_FARMS:
            score += 20
            signals.append(f"malware_risk:http_{http_status}_hijack_or_dead")
        else:
            score += 10
            signals.append(f"malware_risk:http_{http_status}_unreachable")
    if RAW_IP_RE.match(host):
        score += 25
        signals.append("malware_risk:raw_ip_host")
    elif farm == "independent" and any(host.endswith(tld) for tld in HIGH_ABUSE_TLDS):
        score += 22
        signals.append("malware_risk:high_abuse_tld")
    if url.startswith("http://") and mw_v is not None and mw_v <= (1, 25):
        score += 10
        signals.append("malware_risk:insecure_http_eol_mw")

    # ------------------------------------------------------------------
    # 6. Indicators of low-quality / duplicate / auto-gen content (0..25)
    # ------------------------------------------------------------------
    if stub_ratio > 0.70 and not is_curated_non_mw:
        score += 15
        signals.append("quality:high_stub_ratio")
    if total >= 50 and good > 0 and (good / total) < 0.05 and kind == "wiki" and farm != "wikimedia":
        score += 12
        signals.append("quality:under_5pct_content_pages")
    if good >= 100 and edits > 0 and (edits / good) < 1.15 and farm != "wikimedia" and not is_curated_non_mw:
        score += 15
        signals.append("quality:bot_dumped_low_edits_per_page")
    if superseded:
        score += 18
        signals.append("quality:superseded_fork")

    # Protective damping for verified high-value wikis (never suppress Wikimedia / curated giants / >10k active wikis)
    if farm == "wikimedia" or wid in CURATED_NON_MW_PROJECTS:
        score = min(score, 20)
    elif good >= 5000 and active >= 5 and "spam:keyword_match" not in signals and "quality:bot_dumped_low_edits_per_page" not in signals:
        score = max(0, score - 15)

    score = max(0, min(100, score))
    if score >= SUPPRESS_THRESHOLD:
        level = "suppressed"
        default_listed = 0
    elif score >= 40:
        level = "noisy"
        default_listed = 1
    elif score >= 20:
        level = "caution"
        default_listed = 1
    else:
        level = "clean"
        default_listed = 1

    return score, level, signals, default_listed

#!/usr/bin/env python3
"""
Build the Living Wiki Library 3-shard catalog:
  - tier1.db : Open Definition 2.1 wikis (CC0, PD, CC BY, CC BY-SA, GFDL+CC BY-SA)
  - tier2.db : NonCommercial derivative-allowing wikis (CC BY-NC-SA, CC BY-NC; no -ND)
  - tier3.db : Comprehensive world catalog of -ND, copyrighted, and unknown-license wikis plus
               large collaborative knowledge projects with Future-PD & cultural
               snapshot tracking.
  - catalog_all.db : Combined cross-tier index.

Populates live from:
  1. WikiStats 2.2 (all 27 MediaWiki tables — ~100k+ wikis)
  2. Indie Wiki Buddy (dist/v1/all-data.json — 880 canonical indie forks)
  3. Markus-Rost mediawiki-projects-list (projects.json — API/path metadata)
  4. Wikibase Cloud Discovery API (/api/wiki — active Wikibase instances)
  5. Kiwix OPDS v2 catalog (3,700+ ZIM archives matched to wikis)
  6. Wikipedia "List of wikis" (curated multi-engine wikis & licenses)
  7. Curated Tier 3 major collaborative knowledge projects (future-PD readiness)
  8. Hugging Face / Internet Archive / Wikimedia official dump cross-links
"""

import csv
import gzip
import io
import json
import math
import os
import re
import sqlite3
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCHEMA_PATH = ROOT / "schema.sql"
SHARDS_DIR = ROOT / "shards"
DATA_DIR = ROOT / "data"
CACHE_DIR = ROOT / ".cache"

sys.path.insert(0, str(Path(__file__).resolve().parent))
from risk_noise_eval import (  # noqa: E402
    EVAL_VERSION as RISK_NOISE_EVAL_VERSION,
    SUPPRESS_THRESHOLD as RISK_NOISE_SUPPRESS_THRESHOLD,
    evaluate_risk_noise,
)

USER_AGENT = "LivingWikiLibraryCatalog/0.1 (https://github.com/metasj/wiki-catalog; polite metadata cataloger)"

WIKISTATS_TABLES = [
    "wikipedias", "wiktionaries", "wikiquotes", "wikibooks", "wikinews",
    "wikisources", "wikivoyage", "wikiversity", "wmspecials",
    "miraheze", "wikia", "mediawikis", "shoutwiki", "editthis",
    "wikigg", "neoseeker", "w3cwikis", "uncyclomedia", "wikitravel",
    "anarchopedias", "wikifur", "rodovid", "opensuse", "metapedias",
    "scoutwiki", "sourceforge", "gyaanipedias",
]

# Farm-level default license classification when individual si_rights is blank.
# (tier, spdx, confidence)
FARM_LICENSE_DEFAULTS = {
    "wikipedias":    (1, "CC-BY-SA-4.0", "verified_api"),
    "wiktionaries":  (1, "CC-BY-SA-4.0", "verified_api"),
    "wikiquotes":    (1, "CC-BY-SA-4.0", "verified_api"),
    "wikibooks":     (1, "CC-BY-SA-4.0", "verified_api"),
    "wikinews":      (1, "CC-BY-2.5",    "verified_api"),
    "wikisources":   (1, "CC-BY-SA-4.0", "verified_api"),
    "wikivoyage":    (1, "CC-BY-SA-4.0", "verified_api"),
    "wikiversity":   (1, "CC-BY-SA-4.0", "verified_api"),
    "wmspecials":    (1, "CC-BY-SA-4.0", "verified_api"),
    "miraheze":      (1, "CC-BY-SA-4.0", "farm_default"),
    "wikia":         (1, "CC-BY-SA-3.0", "farm_default"),
    "wikigg":        (1, "CC-BY-SA-3.0", "farm_default"),
    "shoutwiki":     (1, "CC-BY-SA-3.0", "farm_default"),
    "opensuse":      (1, "GFDL-1.2-or-later", "farm_default"),
    "scoutwiki":     (1, "CC-BY-SA-3.0", "farm_default"),
    "anarchopedias": (1, "GFDL-1.2-or-later", "farm_default"),
    "wikitravel":    (1, "CC-BY-SA-3.0", "farm_default"),
    "wikifur":       (1, "CC-BY-SA-3.0", "farm_default"),
    "rodovid":       (1, "CC-BY-3.0",    "farm_default"),
    "sourceforge":   (1, "CC-BY-SA-3.0", "inferred"),
    "editthis":      (1, "GFDL-1.2-or-later", "farm_default"),
    "w3cwikis":      (1, "W3C-Document", "farm_default"),
    "uncyclomedia":  (2, "CC-BY-NC-SA-2.0", "farm_default"),
    "neoseeker":     (2, "CC-BY-NC-SA-3.0", "farm_default"),
    "metapedias":    (3, "Unknown",      "unknown"),
    "gyaanipedias":  (3, "Unknown",      "unknown"),
    "mediawikis":    (3, "Unknown",      "unknown"),  # promoted to Tier 1/2 if si_rights or curated list confirms!
}

# Known Fandom exceptions (e.g. Memory Alpha is CC BY-NC 4.0, Lostpedia is CC BY-NC-ND)
HOST_LICENSE_OVERRIDES = {
    "memory-alpha.fandom.com": (2, "CC-BY-NC-4.0", "curated_list"),
    "memory-beta.fandom.com":  (2, "CC-BY-NC-4.0", "curated_list"),
    "lostpedia.fandom.com":    (3, "CC-BY-NC-ND-3.0", "curated_list"),
    "www.wikidata.org":        (1, "CC0-1.0", "verified_api"),
    "commons.wikimedia.org":   (1, "CC-BY-SA-4.0", "verified_api"),
    "en.uesp.net":             (1, "CC-BY-SA-2.5", "curated_list"),
    "uesp.net":                (1, "CC-BY-SA-2.5", "curated_list"),
    "tolkiengateway.net":      (1, "CC-BY-SA-4.0", "curated_list"),
    "www.appropedia.org":      (1, "CC-BY-SA-4.0", "curated_list"),
    "appropedia.org":          (1, "CC-BY-SA-4.0", "curated_list"),
    "wiki.archlinux.org":      (1, "GFDL-1.3-only", "curated_list"),
    "wiki.debian.org":         (1, "GPL-2.0-or-later", "curated_list"),
    "wiki.gentoo.org":         (1, "CC-BY-SA-4.0", "curated_list"),
    "wiki.openstreetmap.org":  (1, "CC-BY-SA-2.0", "curated_list"),
    "minecraft.wiki":          (2, "CC-BY-NC-SA-3.0", "verified_api"),
    "oldschool.runescape.wiki":(2, "CC-BY-NC-SA-3.0", "curated_list"),
    "runescape.wiki":          (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "bulbapedia.bulbagarden.net": (2, "CC-BY-NC-SA-2.5", "curated_list"),
    "www.mariowiki.com":       (1, "CC-BY-SA-4.0", "verified_api"),
    "mariowiki.com":           (1, "CC-BY-SA-4.0", "verified_api"),
    "lietuvai.lt":             (1, "CC-BY-SA-3.0", "verified_api"),
    "wikiapiary.com":          (1, "CC-BY-SA-3.0", "verified_api"),
    "thethirdturn.com":        (2, "CC-BY-NC-SA-4.0", "verified_api"),
    "terraria.wiki.gg":        (2, "CC-BY-NC-SA-4.0", "verified_api"),
    "www.sarna.net":           (1, "CC-BY-SA-3.0", "curated_list"),
    "wiki.tf2.com":            (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "wiki.teamfortress.com":   (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "stardewvalleywiki.com":   (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "hollowknight.wiki":       (1, "CC-BY-SA-4.0", "curated_list"),
    "rationalwiki.org":        (1, "CC-BY-SA-3.0", "curated_list"),
    "encyclopediaofmath.org":  (1, "CC-BY-SA-3.0", "curated_list"),
    "rosettacode.org":         (1, "GFDL-1.2-only", "curated_list"),
    "ncatlab.org":             (1, "CC-BY-4.0", "curated_list"),
    "www.pcgamingwiki.com":    (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "pcgamingwiki.com":        (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "tvtropes.org":            (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "namu.wiki":               (2, "CC-BY-NC-SA-2.0-KR", "curated_list"),
    "www.wikihow.com":         (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "wikihow.com":             (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "fanlore.org":             (2, "CC-BY-NC-3.0", "curated_list"),
    "www.snpedia.com":         (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "snpedia.com":             (2, "CC-BY-NC-SA-3.0", "curated_list"),
    "www.geschichtewiki.wien.gv.at": (3, "CC-BY-NC-ND-4.0", "curated_list"),
    "geschichtewiki.wien.gv.at": (3, "CC-BY-NC-ND-4.0", "curated_list"),
    "wikem.org":               (3, "CC-BY-NC-ND-4.0", "curated_list"),
    "scp-wiki.wikidot.com":    (1, "CC-BY-SA-3.0", "curated_list"),
    "ballotpedia.org":         (3, "Copyrighted", "curated_list"),
    "www.scholarpedia.org":    (3, "Copyrighted", "curated_list"),
    "proteopedia.org":         (3, "Copyrighted", "curated_list"),
    "www.conservapedia.com":   (3, "Copyrighted", "curated_list"),
    "www.wikitree.com":        (3, "Unknown", "curated_list"),
    "baike.baidu.com":         (3, "Copyrighted", "curated_list"),
}

# Curated Tier 3 (and key non-MediaWiki Tier 1/2) major collaborative knowledge projects
# designed for the "Longest Now" / Future Public Domain readiness catalog.
CURATED_KNOWLEDGE_PROJECTS = [
    # --- Major Non-MediaWiki / Open Tier 1 Projects ---
    {
        "wiki_id": "scp-wiki.wikidot.com", "canonical_name": "SCP Foundation Wiki",
        "canonical_url": "https://scp-wiki.wikidot.com/", "host": "scp-wiki.wikidot.com",
        "project_kind": "wiki", "engine": "wikidot", "farm": "wikidot", "language": "en",
        "topic": "Collaborative fiction — science fiction & horror",
        "tier": 1, "license_spdx": "CC-BY-SA-3.0", "license_confidence": "curated_list",
        "good_pages": 17000, "total_pages": 40000, "wikidata_qid": "Q2990929",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("hf_dataset", "https://huggingface.co/datasets/PhilSad/SCP-Wiki-Dataset", "PhilSad/SCP-Wiki-Dataset", "parquet"),
            ("hf_dataset", "https://huggingface.co/datasets/Hyperspace-Technologies/scp-wiki-text", "Hyperspace-Technologies/scp-wiki-text", "parquet"),
        ],
    },
    {
        "wiki_id": "ncatlab.org", "canonical_name": "nLab",
        "canonical_url": "https://ncatlab.org/nlab/show/HomePage", "host": "ncatlab.org",
        "project_kind": "wiki", "engine": "instiki", "farm": "independent", "language": "en",
        "topic": "Research mathematics, category theory, physics, philosophy",
        "tier": 1, "license_spdx": "Open-Attribution", "license_raw": "No formal license; freely reusable if source acknowledged",
        "license_confidence": "curated_list", "good_pages": 18500, "total_pages": 25000,
        "wikidata_qid": "Q6951979", "cultural_snapshot_status": "full_dump", "integration_readiness": "git_markdown",
        "sources": [
            ("github_dataset", "https://github.com/ncatlab/nlab-content", "nLab official Git content mirror (Markdown+LaTeX)", "git"),
        ],
    },
    {
        "wiki_id": "wiki.c2.com", "canonical_name": "WikiWikiWeb (C2)",
        "canonical_url": "https://wiki.c2.com/", "host": "wiki.c2.com",
        "project_kind": "wiki", "engine": "wikiwikiweb", "farm": "independent", "language": "en",
        "topic": "Software design patterns, computing history (world's first wiki, 1995)",
        "tier": 1, "license_spdx": "GPL-2.0-or-later", "license_confidence": "curated_list",
        "good_pages": 35000, "total_pages": 35000, "wikidata_qid": "Q28862",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("cultural_snapshot", "https://archive.org/details/wiki.c2.com", "Internet Archive C2 Wiki dumps", "json"),
        ],
    },
    {
        "wiki_id": "stackexchange.com", "canonical_name": "Stack Exchange Network (180+ Q&A sites)",
        "canonical_url": "https://stackexchange.com/sites", "host": "stackexchange.com",
        "project_kind": "qa_corpus", "engine": "custom", "farm": "stackexchange", "language": "mul",
        "topic": "Q&A across programming, math, physics, history, linguistics, cooking, etc.",
        "tier": 1, "license_spdx": "CC-BY-SA-4.0", "license_raw": "CC BY-SA 2.5/3.0/4.0 by post date",
        "license_confidence": "verified_api", "good_pages": 25000000, "total_pages": 60000000,
        "wikidata_qid": "Q3495447", "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("official_dump", "https://archive.org/details/stackexchange", "Internet Archive Stack Exchange XML data dumps", "xml_7z"),
            ("hf_dataset", "https://huggingface.co/datasets/common-pile/stack_exchange", "Common Pile StackExchange", "jsonl_gz"),
        ],
    },
    {
        "wiki_id": "openstreetmap.org", "canonical_name": "OpenStreetMap Geospatial Database",
        "canonical_url": "https://www.openstreetmap.org/", "host": "openstreetmap.org",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "osm", "language": "mul",
        "topic": "Global collaborative map & geographic entities",
        "tier": 1, "license_spdx": "ODbL-1.0", "license_confidence": "verified_api",
        "good_pages": 100000000, "total_pages": 100000000, "wikidata_qid": "Q936",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("official_dump", "https://planet.openstreetmap.org/", "Planet OSM weekly PBF/XML dumps", "pbf"),
        ],
    },
    {
        "wiki_id": "musicbrainz.org", "canonical_name": "MusicBrainz Open Music Encyclopedia",
        "canonical_url": "https://musicbrainz.org/", "host": "musicbrainz.org",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "metabrainz", "language": "mul",
        "topic": "Structured music metadata (artists, releases, recordings, works)",
        "tier": 1, "license_spdx": "CC0-1.0", "license_confidence": "verified_api",
        "good_pages": 45000000, "total_pages": 45000000, "wikidata_qid": "Q14005",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("official_dump", "https://data.metabrainz.org/pub/musicbrainz/data/fullexport/", "MusicBrainz Postgres full exports", "sql_tar"),
        ],
    },
    {
        "wiki_id": "openlibrary.org", "canonical_name": "Open Library (Internet Archive)",
        "canonical_url": "https://openlibrary.org/", "host": "openlibrary.org",
        "project_kind": "collaborative_db", "engine": "infogami", "farm": "internet_archive", "language": "mul",
        "topic": "Collaborative book catalog (one web page per book ever published)",
        "tier": 1, "license_spdx": "CC0-1.0", "license_confidence": "verified_api",
        "good_pages": 35000000, "total_pages": 50000000, "wikidata_qid": "Q1201876",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("official_dump", "https://openlibrary.org/developers/dumps", "Open Library monthly bulk JSONL dumps", "jsonl_gz"),
        ],
    },
    {
        "wiki_id": "github.com/wikis", "canonical_name": "GitHub Public Repository Wikis (Farm)",
        "canonical_url": "https://github.com/", "host": "github.com",
        "project_kind": "code_wiki_farm", "engine": "gollum", "farm": "github", "language": "mul",
        "topic": "Millions of open-source software & technical documentation wikis (*.wiki.git)",
        "tier": 1, "license_spdx": "Mixed-OSI", "license_raw": "Inherits parent repo SPDX license (verify per repo)",
        "license_confidence": "inferred", "good_pages": 5000000, "total_pages": 15000000,
        "wikidata_qid": "Q364", "cultural_snapshot_status": "partial_warc", "integration_readiness": "git_markdown",
        "sources": [
            ("registry_ref", "https://www.gharchive.org/", "GH Archive event stream (WikiEvent)", "jsonl_gz"),
            ("cultural_snapshot", "https://www.softwareheritage.org/", "Software Heritage Archive", "git"),
        ],
    },
    # --- Major Tier 2 (NC / ND) Non-MediaWiki or Key Wikis ---
    {
        "wiki_id": "tvtropes.org", "canonical_name": "TV Tropes",
        "canonical_url": "https://tvtropes.org/", "host": "tvtropes.org",
        "project_kind": "wiki", "engine": "pmwiki_custom", "farm": "independent", "language": "en",
        "topic": "Narrative tropes, media conventions, and cultural analysis",
        "tier": 2, "license_spdx": "CC-BY-NC-SA-3.0", "license_confidence": "curated_list",
        "good_pages": 551245, "total_pages": 651522, "wikidata_qid": "Q2537428",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "custom_parser_needed",
        "pd_horizon_notes": "CC BY-NC-SA 3.0; eligible for non-commercial Tier 2 shard now, Tier 1 only upon relicensing or PD expiration (~2120+).",
        "estimated_pd_year": 2120,
        "sources": [
            ("hf_dataset", "https://huggingface.co/datasets/RyokoExtra/TvTroper", "RyokoExtra/TvTroper (651k pages)", "parquet"),
            ("hf_dataset", "https://huggingface.co/datasets/KaraKaraWitch/TvTroper-2025", "KaraKaraWitch/TvTroper-2025", "parquet"),
        ],
    },
    {
        "wiki_id": "namu.wiki", "canonical_name": "Namuwiki",
        "canonical_url": "https://namu.wiki/", "host": "namu.wiki",
        "project_kind": "wiki", "engine": "theseed", "farm": "independent", "language": "ko",
        "topic": "Korean-language general & pop-culture encyclopedia",
        "tier": 2, "license_spdx": "CC-BY-NC-SA-2.0-KR", "license_confidence": "curated_list",
        "good_pages": 1200000, "total_pages": 2000000, "wikidata_qid": "Q19832200",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "custom_parser_needed",
        "pd_horizon_notes": "CC BY-NC-SA 2.0 KR; uses NamuMark syntax (TheSeed engine). Regular community JSON dumps exist.",
        "estimated_pd_year": 2120,
        "sources": [
            ("hf_dataset", "https://huggingface.co/datasets/heegyu/namuwiki", "heegyu/namuwiki", "parquet"),
            ("hf_dataset", "https://huggingface.co/datasets/wseo/namuwiki", "wseo/namuwiki", "parquet"),
        ],
    },
    {
        "wiki_id": "wikihow.com", "canonical_name": "wikiHow",
        "canonical_url": "https://www.wikihow.com/", "host": "wikihow.com",
        "project_kind": "wiki", "engine": "mediawiki", "farm": "independent", "language": "mul",
        "topic": "How-to guides & instructional manuals across 19+ languages",
        "tier": 2, "license_spdx": "CC-BY-NC-SA-3.0", "license_confidence": "curated_list",
        "good_pages": 240000, "total_pages": 350000, "wikidata_qid": "Q1262738",
        "cultural_snapshot_status": "partial_warc", "integration_readiness": "structured_api_export",
        "pd_horizon_notes": "CC BY-NC-SA 3.0; MediaWiki-derived with custom step schema.",
        "estimated_pd_year": 2120,
        "sources": [
            ("hf_dataset", "https://huggingface.co/datasets/b-mc2/wikihow_lists", "b-mc2/wikihow_lists", "csv"),
            ("api_mediawiki", "https://www.wikihow.com/api.php", "wikiHow MediaWiki API", "api_json"),
        ],
    },
    {
        "wiki_id": "wikimapia.org", "canonical_name": "Wikimapia",
        "canonical_url": "https://wikimapia.org/", "host": "wikimapia.org",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "independent", "language": "mul",
        "topic": "Collaborative polygonal place descriptions in 35 languages",
        "tier": 2, "license_spdx": "CC-BY-NC-SA-3.0", "license_confidence": "curated_list",
        "good_pages": 13300000, "total_pages": 30000000, "wikidata_qid": "Q187491",
        "cultural_snapshot_status": "wayback_only", "integration_readiness": "custom_parser_needed",
        "pd_horizon_notes": "High archival risk (aging infrastructure, no public bulk dump); needs cultural snapshot preservation.",
        "estimated_pd_year": 2120,
        "sources": [],
    },
    {
        "wiki_id": "nccommons.org", "canonical_name": "NC Commons",
        "canonical_url": "https://nccommons.org/", "host": "nccommons.org",
        "project_kind": "media_wiki", "engine": "mediawiki", "farm": "independent", "language": "mul",
        "topic": "Non-commercial Creative Commons media repository (MediaWiki + Internet Archive storage backend, Wiki Project Med)",
        "tier": 2, "license_spdx": "CC-BY-NC-SA-4.0",
        "license_raw": "Mixed per-file CC BY-NC / CC BY-NC-SA (filter strictly to derivative-allowing NC/NC-SA licenses on ingest)",
        "license_confidence": "curated_list",
        "good_pages": 1000000, "total_pages": 1000000, "files_count": 1000000,
        "wikidata_qid": "Q111585845",
        "cultural_snapshot_status": "partial_warc", "integration_readiness": "structured_api_export",
        "pd_horizon_notes": "MediaWiki repository operated by Wiki Project Med Foundation with Internet Archive storage partnership. Hosts >1M media files across NC licenses (must filter out any NoDerivatives items per file during Tier 2 NC-SA ingestion). Note: live /w/api.php currently enforces bot verification and robots.txt sets Disallow: /w/ and Crawl-delay: 2.",
        "estimated_pd_year": 2120,
        "sources": [
            ("api_mediawiki", "https://nccommons.org/w/api.php", "NC Commons MediaWiki API (bot-gated; coordinate with operator / IA storage)", "api_json"),
            ("cultural_snapshot", "https://archive.org/search?query=nccommons", "Internet Archive partnered media items for NC Commons", "media"),
        ],
    },
    {
        "wiki_id": "openverse.org", "canonical_name": "Openverse",
        "canonical_url": "https://openverse.org/", "host": "openverse.org",
        "project_kind": "media_wiki", "engine": "custom", "farm": "openverse", "language": "mul",
        "topic": "Open-licensed media catalog & search engine indexing 924M+ CC images and audio across 55 providers (Flickr, iNaturalist, Wikimedia Commons, Europeana, Smithsonian, Freesound, Jamendo)",
        "tier": 2, "license_spdx": "CC-BY-NC-SA-4.0",
        "license_raw": "Mixed per-item CC licenses (query API with ?license=by-nc-sa,by-nc or ?license_type=modification for Tier 2 NC-SA; open CC0/BY/BY-SA subset also eligible for Tier 1)",
        "license_confidence": "verified_api",
        "good_pages": 924216194, "total_pages": 924216194, "files_count": 924216194,
        "wikidata_qid": "Q111382404",
        "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "pd_horizon_notes": "Stewarded by WordPress / Creative Commons community. Live API (2026-12) indexes 918,954,405 images (52 sources) + 5,261,789 audio (3 sources) = 924,216,194 items. Placed in Tier 2 because it aggregates NC/NC-SA media alongside open licenses; strictly filter API queries to exclude NoDerivatives (e.g., license=by-nc-sa,by-nc or license_type=modification).",
        "estimated_pd_year": 2120,
        "sources": [
            ("api_rest", "https://api.openverse.org/v1/", "Openverse REST API v1 (supports per-license filtering)", "api_json"),
            ("api_rest", "https://api.openverse.org/v1/images/stats/", "Openverse live image provider catalog (52 sources, 918.95M items)", "api_json"),
            ("api_rest", "https://api.openverse.org/v1/audio/stats/", "Openverse live audio provider catalog (3 sources, 5.26M items)", "api_json"),
            ("github_dataset", "https://github.com/WordPress/openverse", "WordPress/openverse open-source catalog & Airflow ingestion pipelines", "git"),
        ],
    },
    # --- Tier 3: Large Copyrighted / Closed / Cultural-Snapshot Knowledge Projects ---
    {
        "wiki_id": "baike.baidu.com", "canonical_name": "Baidu Baike",
        "canonical_url": "https://baike.baidu.com/", "host": "baike.baidu.com",
        "project_kind": "encyclopedia", "engine": "custom", "farm": "baidu", "language": "zh",
        "topic": "Simplified Chinese collaborative encyclopedia (largest Chinese encyclopedia)",
        "tier": 3, "license_spdx": "Copyrighted", "license_confidence": "curated_list",
        "good_pages": 27482961, "total_pages": 27482961, "wikidata_qid": "Q803722",
        "cultural_snapshot_status": "common_crawl_only", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Proprietary corporate TOS (PRC copyright: 50 yrs corporate / life+50). Partially captured in Common Crawl & Wayback Machine; requires HTML-to-Markdown structured extraction when rights clear.",
        "estimated_pd_year": 2076,
        "sources": [
            ("cultural_snapshot", "https://web.archive.org/web/*/https://baike.baidu.com/item/*", "Wayback Machine snapshots", "warc"),
            ("cultural_snapshot", "https://index.commoncrawl.org/", "Common Crawl CDX index (baike.baidu.com)", "warc"),
        ],
    },
    {
        "wiki_id": "baike.com", "canonical_name": "Baike.com (Douyin / Hudong Baike)",
        "canonical_url": "https://www.baike.com/", "host": "baike.com",
        "project_kind": "encyclopedia", "engine": "custom", "farm": "bytedance", "language": "zh",
        "topic": "Simplified Chinese collaborative encyclopedia",
        "tier": 3, "license_spdx": "Copyrighted", "license_confidence": "curated_list",
        "good_pages": 15180000, "total_pages": 15180000, "wikidata_qid": "Q1338047",
        "cultural_snapshot_status": "common_crawl_only", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Proprietary ByteDance platform; archived intermittently in Common Crawl / Wayback.",
        "estimated_pd_year": 2076,
        "sources": [
            ("cultural_snapshot", "https://web.archive.org/web/*/https://www.baike.com/*", "Wayback Machine snapshots", "warc"),
        ],
    },
    {
        "wiki_id": "baike.sogou.com", "canonical_name": "Sogou Baike",
        "canonical_url": "https://baike.sogou.com/", "host": "baike.sogou.com",
        "project_kind": "encyclopedia", "engine": "custom", "farm": "tencent", "language": "zh",
        "topic": "Simplified Chinese collaborative encyclopedia",
        "tier": 3, "license_spdx": "Copyrighted", "license_confidence": "curated_list",
        "good_pages": 900000, "total_pages": 900000, "wikidata_qid": "Q10935601",
        "cultural_snapshot_status": "common_crawl_only", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Proprietary Tencent/Sogou platform.",
        "estimated_pd_year": 2076,
        "sources": [],
    },
    {
        "wiki_id": "ballotpedia.org", "canonical_name": "Ballotpedia",
        "canonical_url": "https://ballotpedia.org/", "host": "ballotpedia.org",
        "project_kind": "wiki", "engine": "mediawiki", "farm": "independent", "language": "en",
        "topic": "United States elections, ballot measures, courts, and public policy",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "All rights reserved (former GFDL pre-2013)",
        "license_confidence": "curated_list", "good_pages": 550069, "total_pages": 1200000,
        "wikidata_qid": "Q4851899", "cultural_snapshot_status": "wayback_only", "integration_readiness": "drop_in_mediawiki_xml",
        "pd_horizon_notes": "MediaWiki engine makes future PD integration trivial once copyright clears or if Ballotpedia restores an open license; pre-2013 content was GFDL.",
        "estimated_pd_year": 2121,
        "sources": [
            ("api_mediawiki", "https://ballotpedia.org/wiki/api.php", "Ballotpedia MediaWiki API (metadata check)", "api_json"),
            ("cultural_snapshot", "https://web.archive.org/web/*/https://ballotpedia.org/*", "Wayback Machine snapshots", "warc"),
        ],
    },
    {
        "wiki_id": "wikitree.com", "canonical_name": "WikiTree",
        "canonical_url": "https://www.wikitree.com/", "host": "wikitree.com",
        "project_kind": "wiki", "engine": "mediawiki_custom", "farm": "independent", "language": "en",
        "topic": "Collaborative global family tree & genealogical profiles",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Free to view/edit; no blanket open redistribution license",
        "license_confidence": "curated_list", "good_pages": 11148296, "total_pages": 35000000,
        "wikidata_qid": "Q1074931", "cultural_snapshot_status": "wayback_only", "integration_readiness": "structured_api_export",
        "pd_horizon_notes": "Genealogical facts are non-copyrightable in many jurisdictions (Feist), though narrative biographies are copyrighted; privacy rules govern living persons.",
        "estimated_pd_year": 2121,
        "sources": [
            ("cultural_snapshot", "https://web.archive.org/web/*/https://www.wikitree.com/*", "Wayback Machine snapshots", "warc"),
        ],
    },
    {
        "wiki_id": "scholarpedia.org", "canonical_name": "Scholarpedia",
        "canonical_url": "http://www.scholarpedia.org/", "host": "scholarpedia.org",
        "project_kind": "wiki", "engine": "mediawiki", "farm": "independent", "language": "en",
        "topic": "Peer-reviewed encyclopedia written by invited academic experts",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Mixed: Author copyright / CC BY-NC-SA 3.0 / GFDL per article",
        "license_confidence": "curated_list", "good_pages": 1812, "total_pages": 8000,
        "wikidata_qid": "Q189167", "cultural_snapshot_status": "partial_warc", "integration_readiness": "drop_in_mediawiki_xml",
        "pd_horizon_notes": "Article-level license split: some articles are CC BY-NC-SA or GFDL and could be split into Tier 1/2 upon per-page license parsing.",
        "estimated_pd_year": 2105,
        "sources": [
            ("cultural_snapshot", "https://archive.org/search?query=scholarpedia", "Internet Archive Scholarpedia snapshots", "warc"),
        ],
    },
    {
        "wiki_id": "proteopedia.org", "canonical_name": "Proteopedia",
        "canonical_url": "https://proteopedia.org/", "host": "proteopedia.org",
        "project_kind": "wiki", "engine": "mediawiki", "farm": "independent", "language": "en",
        "topic": "3D encyclopedia of proteins and biomolecules",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Copyrighted (Weizmann Institute; free non-commercial reading)",
        "license_confidence": "curated_list", "good_pages": 191915, "total_pages": 250000,
        "wikidata_qid": "Q7251500", "cultural_snapshot_status": "wayback_only", "integration_readiness": "drop_in_mediawiki_xml",
        "pd_horizon_notes": "Academic MediaWiki with JSmol 3D scene scripts; institutional open-license grant is the fastest path to Tier 1.",
        "estimated_pd_year": 2120,
        "sources": [],
    },
    {
        "wiki_id": "knowyourmeme.com", "canonical_name": "Know Your Meme",
        "canonical_url": "https://knowyourmeme.com/", "host": "knowyourmeme.com",
        "project_kind": "wiki", "engine": "custom", "farm": "independent", "language": "en",
        "topic": "Internet culture, memes, viral phenomena documentation",
        "tier": 3, "license_spdx": "Copyrighted", "license_confidence": "curated_list",
        "good_pages": 35000, "total_pages": 150000, "wikidata_qid": "Q2071334",
        "cultural_snapshot_status": "wayback_only", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Commercial media property (Literally Media); heavily captured in Wayback & Common Crawl.",
        "estimated_pd_year": 2121,
        "sources": [
            ("cultural_snapshot", "https://web.archive.org/web/*/https://knowyourmeme.com/memes/*", "Wayback Machine snapshots", "warc"),
        ],
    },
    {
        "wiki_id": "imdb.com", "canonical_name": "IMDb (Internet Movie Database)",
        "canonical_url": "https://www.imdb.com/", "host": "imdb.com",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "amazon", "language": "en",
        "topic": "Collaborative film, TV, cast, and crew database",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Non-commercial datasets only (datasets.imdbws.com); database copyrighted",
        "license_confidence": "curated_list", "good_pages": 11000000, "total_pages": 25000000,
        "wikidata_qid": "Q37312", "cultural_snapshot_status": "partial_warc", "integration_readiness": "structured_api_export",
        "pd_horizon_notes": "Structured TSV exports exist under non-commercial personal license (datasets.imdbws.com); factual filmography data aligns directly to Wikidata QIDs.",
        "estimated_pd_year": 2121,
        "sources": [
            ("official_dump", "https://datasets.imdbws.com/", "IMDb Non-Commercial TSV Datasets (personal/non-commercial only)", "tsv_gz"),
        ],
    },
    {
        "wiki_id": "discogs.com", "canonical_name": "Discogs Music Database",
        "canonical_url": "https://www.discogs.com/", "host": "discogs.com",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "independent", "language": "en",
        "topic": "Crowdsourced discography of physical & digital music releases",
        "tier": 1, "license_spdx": "CC0-1.0", "license_raw": "Monthly XML data dumps released under CC0 No Rights Reserved",
        "license_confidence": "verified_api", "good_pages": 18000000, "total_pages": 30000000,
        "wikidata_qid": "Q504063", "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("official_dump", "https://data.discogs.com/", "Discogs CC0 Monthly XML Data Dumps", "xml_gz"),
        ],
    },
    {
        "wiki_id": "goodreads.com", "canonical_name": "Goodreads",
        "canonical_url": "https://www.goodreads.com/", "host": "goodreads.com",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "amazon", "language": "en",
        "topic": "Crowdsourced book catalog, lists, and reader reviews",
        "tier": 3, "license_spdx": "Copyrighted", "license_confidence": "curated_list",
        "good_pages": 15000000, "total_pages": 100000000, "wikidata_qid": "Q2359213",
        "cultural_snapshot_status": "partial_warc", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Closed Amazon subsidiary; API deprecated 2020. Partial academic datasets (UCSD Book Graph) and Wayback snapshots preserve historical catalog.",
        "estimated_pd_year": 2121,
        "sources": [],
    },
    {
        "wiki_id": "boardgamegeek.com", "canonical_name": "BoardGameGeek",
        "canonical_url": "https://boardgamegeek.com/", "host": "boardgamegeek.com",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "independent", "language": "en",
        "topic": "Collaborative tabletop & board game encyclopedia and taxonomy",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Non-commercial XML API2 only; user wiki descriptions proprietary TOS",
        "license_confidence": "curated_list", "good_pages": 160000, "total_pages": 500000,
        "wikidata_qid": "Q887528", "cultural_snapshot_status": "wayback_only", "integration_readiness": "structured_api_export",
        "pd_horizon_notes": "Rich structured XML API2 (non-commercial) + wiki mechanics/designers taxonomy.",
        "estimated_pd_year": 2121,
        "sources": [
            ("api_rest", "https://boardgamegeek.com/xmlapi2/", "BGG XML API2 (non-commercial)", "xml"),
        ],
    },
    {
        "wiki_id": "genius.com", "canonical_name": "Genius (Lyric & Cultural Annotations)",
        "canonical_url": "https://genius.com/", "host": "genius.com",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "independent", "language": "en",
        "topic": "Collaborative song lyrics and line-by-line cultural annotations",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Licensed lyrics (music publishers) + proprietary community annotations",
        "license_confidence": "curated_list", "good_pages": 25000000, "total_pages": 25000000,
        "wikidata_qid": "Q3419343", "cultural_snapshot_status": "common_crawl_only", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Dual copyright layer: underlying song lyrics enter PD per composition date; user annotations follow separate term.",
        "estimated_pd_year": 2121,
        "sources": [],
    },
    {
        "wiki_id": "inaturalist.org", "canonical_name": "iNaturalist",
        "canonical_url": "https://www.inaturalist.org/", "host": "inaturalist.org",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "independent", "language": "mul",
        "topic": "Citizen-science biodiversity observations & species taxonomy",
        "tier": 1, "license_spdx": "CC-BY-4.0", "license_raw": "Per-observation CC0/CC BY/CC BY-NC; GBIF Research-Grade subset is CC0/CC BY/CC BY-NC filtered",
        "license_confidence": "verified_api", "good_pages": 200000000, "total_pages": 200000000,
        "wikidata_qid": "Q16958215", "cultural_snapshot_status": "full_dump", "integration_readiness": "structured_api_export",
        "sources": [
            ("official_dump", "https://registry.opendata.aws/inaturalist-open-data/", "iNaturalist Open Data on AWS (CC0/CC BY/CC BY-SA subset)", "csv_gz"),
            ("official_dump", "https://www.gbif.org/dataset/50c9509d-22c7-4a22-a47d-8c48425ef4a7", "GBIF Research-Grade Observations", "dwc_a"),
        ],
    },
    {
        "wiki_id": "britannica.com", "canonical_name": "Encyclopaedia Britannica (Modern Online)",
        "canonical_url": "https://www.britannica.com/", "host": "britannica.com",
        "project_kind": "encyclopedia", "engine": "custom", "farm": "independent", "language": "en",
        "topic": "General reference encyclopedia (1911 11th ed. is already Public Domain / Tier 1)",
        "tier": 3, "license_spdx": "Copyrighted", "license_confidence": "curated_list",
        "good_pages": 120000, "total_pages": 120000, "wikidata_qid": "Q455",
        "cultural_snapshot_status": "wayback_only", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Pre-1931 editions already Public Domain (Wikisource / Internet Archive). Rolling annual PD release by edition year.",
        "estimated_pd_year": 2121,
        "sources": [
            ("cultural_snapshot", "https://en.wikisource.org/wiki/1911_Encyclop%C3%A6dia_Britannica", "1911 11th Edition (Public Domain on Wikisource)", "mediawiki_xml"),
        ],
    },
    {
        "wiki_id": "reddit.com/wikis", "canonical_name": "Reddit Subreddit Wikis",
        "canonical_url": "https://www.reddit.com/", "host": "reddit.com",
        "project_kind": "wiki", "engine": "custom", "farm": "reddit", "language": "mul",
        "topic": "Tens of thousands of community-curated FAQs, guides, and topic wikis",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "User-owned copyright with broad Reddit platform license; restrictive API TOS",
        "license_confidence": "curated_list", "good_pages": 500000, "total_pages": 1000000,
        "wikidata_qid": "Q1136", "cultural_snapshot_status": "partial_warc", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Already Markdown natively! High archival fragility (deleted/private subreddits). Partially preserved in Wayback & Pushshift-era archives.",
        "estimated_pd_year": 2121,
        "sources": [
            ("cultural_snapshot", "https://web.archive.org/web/*/https://www.reddit.com/r/*/wiki/*", "Wayback Machine subreddit wiki snapshots", "warc"),
        ],
    },
    {
        "wiki_id": "diplopedia.state.gov", "canonical_name": "Diplopedia (U.S. Dept. of State)",
        "canonical_url": "https://www.state.gov/", "host": "diplopedia.state.gov",
        "project_kind": "wiki", "engine": "mediawiki", "farm": "us_gov", "language": "en",
        "topic": "U.S. diplomatic affairs & foreign relations internal wiki",
        "tier": 3, "license_spdx": "US-Gov-Internal", "license_raw": "Internal network; US federal employee works are Public Domain (17 USC 105) if declassified/released",
        "license_confidence": "curated_list", "good_pages": 25000, "total_pages": 35000,
        "wikidata_qid": "Q5279814", "cultural_snapshot_status": "none_known", "integration_readiness": "manual_negotiation",
        "pd_horizon_notes": "US Government work (17 U.S.C. § 105 PD); integration trigger is FOIA / NARA declassification & public release rather than copyright expiration.",
        "estimated_pd_year": 2056,
        "sources": [],
    },
    {
        "wiki_id": "archiveofourown.org", "canonical_name": "Archive of Our Own (AO3) — Tag Wrangling Taxonomy",
        "canonical_url": "https://archiveofourown.org/", "host": "archiveofourown.org",
        "project_kind": "collaborative_db", "engine": "custom", "farm": "otw", "language": "mul",
        "topic": "Transformative works archive & world's largest volunteer folksonomy/tag graph",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Individual author copyrights; OTW public tag taxonomy metadata",
        "license_confidence": "curated_list", "good_pages": 14000000, "total_pages": 14000000,
        "wikidata_qid": "Q4787266", "cultural_snapshot_status": "partial_warc", "integration_readiness": "manual_negotiation",
        "pd_horizon_notes": "Tag ontology itself is an extraordinary model for folksonomy-to-canonical harmonization; works remain author-copyrighted.",
        "estimated_pd_year": 2121,
        "sources": [],
    },
    {
        "wiki_id": "wolframalpha.com", "canonical_name": "MathWorld (Wolfram)",
        "canonical_url": "https://mathworld.wolfram.com/", "host": "mathworld.wolfram.com",
        "project_kind": "encyclopedia", "engine": "custom", "farm": "wolfram", "language": "en",
        "topic": "Comprehensive mathematical reference encyclopedia",
        "tier": 3, "license_spdx": "Copyrighted", "license_confidence": "curated_list",
        "good_pages": 14000, "total_pages": 14000, "wikidata_qid": "Q19766",
        "cultural_snapshot_status": "wayback_only", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Proprietary Wolfram Research copyright; cross-referenced heavily by Wikipedia & nLab.",
        "estimated_pd_year": 2120,
        "sources": [
            ("cultural_snapshot", "https://web.archive.org/web/*/https://mathworld.wolfram.com/*", "Wayback Machine snapshots", "warc"),
        ],
    },
    {
        "wiki_id": "plato.stanford.edu", "canonical_name": "Stanford Encyclopedia of Philosophy (SEP)",
        "canonical_url": "https://plato.stanford.edu/", "host": "plato.stanford.edu",
        "project_kind": "encyclopedia", "engine": "custom", "farm": "stanford", "language": "en",
        "topic": "Peer-reviewed scholarly philosophy reference work",
        "tier": 3, "license_spdx": "Copyrighted", "license_raw": "Open access to read; copyright retained by Stanford/authors (quarterly archives)",
        "license_confidence": "curated_list", "good_pages": 1850, "total_pages": 1850,
        "wikidata_qid": "Q824553", "cultural_snapshot_status": "full_dump", "integration_readiness": "html_warc_extraction",
        "pd_horizon_notes": "Official quarterly archived editions preserved by Stanford & LOCKSS; clean semantic HTML.",
        "estimated_pd_year": 2120,
        "sources": [
            ("cultural_snapshot", "https://plato.stanford.edu/archives/", "Official quarterly SEP archives", "html"),
        ],
    },
]


def fetch_cached(url: str, cache_name: str, max_age_hours: int = 24) -> str:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    p = CACHE_DIR / cache_name
    if p.exists() and (time.time() - p.stat().st_mtime) < max_age_hours * 3600:
        return p.read_text(encoding="utf-8", errors="replace")
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with urllib.request.urlopen(req, timeout=45) as resp:
        data = resp.read().decode("utf-8", errors="replace")
    p.write_text(data, encoding="utf-8")
    return data


def normalize_host(url_or_host: str) -> str:
    s = (url_or_host or "").strip()
    if not s:
        return ""
    if s.startswith("//"):
        s = "https:" + s
    if "://" not in s:
        s = "https://" + s
    parsed = urllib.parse.urlparse(s)
    host = (parsed.netloc or "").lower().strip()
    if host.startswith("www.") and host.count(".") >= 2:
        # Keep www. only for wikidata/mediawiki where canonical, otherwise strip
        if host not in ("www.wikidata.org", "www.mediawiki.org", "www.wikifunctions.org"):
            host = host[4:]
    # Preserve language path for multilingual fandom (e.g. foo.fandom.com/fr)
    path = (parsed.path or "").strip("/")
    if host.endswith(".fandom.com") and path and "/" not in path and len(path) <= 5:
        return f"{host}/{path.lower()}"
    return host


def parse_int(val) -> int:
    try:
        return int(float(str(val).strip()))
    except Exception:
        return 0


def parse_float(val) -> float:
    try:
        return float(str(val).strip())
    except Exception:
        return 0.0


def classify_license_text(raw: str) -> tuple[int, str, str] | None:
    """Parse free-text license string into (tier, spdx, confidence)."""
    if not raw:
        return None
    s = raw.lower()
    if "cc0" in s or "public domain" in s or "zero/1.0" in s:
        return (1, "CC0-1.0", "verified_api")
    if "by-nc-nd" in s or "nc-nd" in s or (("noncommercial" in s or "non-commercial" in s) and ("noderiv" in s or "no-deriv" in s or "no deriv" in s)):
        ver = "4.0" if "4.0" in s else ("2.5" if "2.5" in s else "3.0")
        return (3, f"CC-BY-NC-ND-{ver}", "verified_api")
    if "by-nd" in s or "noderiv" in s or "no-deriv" in s or "no deriv" in s:
        ver = "4.0" if "4.0" in s else ("2.5" if "2.5" in s else "3.0")
        return (3, f"CC-BY-ND-{ver}", "verified_api")
    if "by-nc-sa" in s or "nc-sa" in s or "noncommercial-sharealike" in s or (("noncommercial" in s or "non-commercial" in s) and "share" in s):
        ver = "4.0" if "4.0" in s else ("2.5" if "2.5" in s else ("2.0" if "2.0" in s else "3.0"))
        return (2, f"CC-BY-NC-SA-{ver}", "verified_api")
    if "by-nc" in s or "noncommercial" in s or "non-commercial" in s:
        ver = "4.0" if "4.0" in s else ("2.5" if "2.5" in s else "3.0")
        return (2, f"CC-BY-NC-{ver}", "verified_api")
    if "by-sa" in s or "sharealike" in s or "share-alike" in s or "share alike" in s:
        ver = "4.0" if "4.0" in s else ("2.5" if "2.5" in s else ("2.0" if "2.0" in s else "3.0"))
        return (1, f"CC-BY-SA-{ver}", "verified_api")
    if "creative commons attribution" in s or "cc-by" in s or "cc by" in s or "/licenses/by/" in s:
        ver = "4.0" if "4.0" in s else ("2.5" if "2.5" in s else "3.0")
        return (1, f"CC-BY-{ver}", "verified_api")
    if "gnu free documentation" in s or "gfdl" in s:
        return (1, "GFDL-1.2-or-later", "verified_api")
    if "odbl" in s:
        return (1, "ODbL-1.0", "verified_api")
    if "gnu general public" in s or "gpl" in s:
        return (1, "GPL-2.0-or-later", "verified_api")
    if "mit license" in s or "apache" in s or "bsd" in s:
        return (1, "Permissive-OSS", "verified_api")
    if "copyright" in s or "all rights reserved" in s or "fair use" in s:
        return (3, "Copyrighted", "verified_api")
    return None


def parse_mw_version(gen: str) -> tuple[int, int] | None:
    m = re.search(r"MediaWiki\s+(\d+)\.(\d+)", gen or "")
    if m:
        return int(m.group(1)), int(m.group(2))
    return None


def compute_endangered(entry: dict, sources: list[tuple]) -> tuple[int, str, list[str], float]:
    """Compute endangered score (0..100), level, explicit reasons, and rescue priority."""
    score = 0
    reasons = []

    farm = entry["farm"]
    http_status = entry.get("http_status") or 0
    good = entry.get("good_pages") or 0
    active = entry.get("active_users") or 0
    admins = entry.get("admins_count") or 0
    gen = entry.get("engine_version") or ""
    superseded = bool(entry.get("superseded_by"))

    source_types = {s[0] for s in sources}
    has_durable_dump = bool(source_types & {"official_dump", "ia_wikiteam", "kiwix_zim", "hf_dataset", "github_dataset"})

    # 1. HTTP availability failure
    if http_status and http_status not in (200, 301, 302):
        if http_status in (404, 410):
            score += 35
            reasons.append(f"http_{http_status}_gone")
        elif http_status >= 500 or http_status == 892:
            score += 20
            reasons.append(f"http_{http_status}_unstable_or_blocked")
        elif http_status == 403:
            score += 10
            reasons.append("http_403_bot_blocked")

    # 2. Aging / unpatched MediaWiki version
    ver = parse_mw_version(gen)
    if ver:
        maj, minor = ver
        if maj == 1 and minor < 35:
            score += 25
            reasons.append(f"eol_mediawiki_{maj}.{minor}")
        elif maj == 1 and minor < 39:
            score += 12
            reasons.append(f"aging_mediawiki_{maj}.{minor}")

    # 3. Farm stability / dormancy / enclosure risk
    if farm in ("editthis", "sourceforge", "referata", "wikkii", "wiki-site", "skywiki"):
        score += 25
        reasons.append(f"unstable_or_dead_farm_{farm}")
    elif farm == "shoutwiki":
        score += 15
        reasons.append("legacy_farm_shoutwiki")
    elif farm == "miraheze" and active == 0 and good >= 20:
        score += 18
        reasons.append("miraheze_dormancy_deletion_risk")
    elif farm in ("wikia", "fandom"):
        if superseded:
            score += 5
            reasons.append("superseded_by_indie_fork")
        else:
            score += 10
            reasons.append("corporate_farm_enclosure_risk")
    elif farm == "independent" and entry["project_kind"] == "wiki":
        score += 8
        reasons.append("self_hosted_single_operator_risk")

    # 4. Maintainer / activity drought on valuable wikis
    if good >= 500 and active == 0 and farm not in ("wikia", "fandom", "uncyclomedia", "wikifur", "anarchopedias", "rodovid"):
        # Note: WikiStats doesn't report activeusers for fandom/uncyclomedia
        score += 15
        reasons.append("zero_active_users_high_content")
    if good >= 200 and admins == 1 and farm == "independent":
        score += 10
        reasons.append("single_admin_bus_factor")

    # 5. Archival gap
    if not has_durable_dump:
        if farm in ("wikimedia", "wikipedias", "wiktionaries", "wikisources", "wikibooks", "wikiquotes", "wikinews", "wikivoyage", "wikiversity", "wmspecials"):
            pass
        elif farm == "miraheze":
            # Miraheze publishes monthly dumps to IA
            pass
        else:
            score += 22
            reasons.append("no_known_public_dump_linked")

    score = min(100, score)
    if http_status in (404, 410) and has_durable_dump:
        level = "archived_only"
    elif score >= 65:
        level = "critical"
    elif score >= 45:
        level = "high"
    elif score >= 25:
        level = "elevated"
    else:
        level = "low"

    rescue_priority = round(score * math.log10(max(good, 1) + 1), 2)
    return score, level, reasons, rescue_priority


def infer_engagement(entry: dict, sources: list[tuple]) -> tuple[str, dict]:
    """Infer healthiest engagement channel and polite client defaults even without agents.md."""
    source_types = {s[0] for s in sources}
    farm = entry["farm"]
    engine = entry["engine"]
    tier = entry["tier"]

    if tier == 3 and entry["project_kind"] != "wiki":
        mode = "catalog_only"
    elif "hf_dataset" in source_types and tier == 1:
        mode = "hf_dataset"
    elif "official_dump" in source_types:
        mode = "official_dump"
    elif "kiwix_zim" in source_types:
        mode = "kiwix_zim"
    elif "ia_wikiteam" in source_types and (entry.get("http_status") in (404, 410) or (entry.get("active_users") == 0 and farm != "fandom")):
        mode = "ia_wikiteam"
    elif "mcp_server" in source_types:
        mode = "mcp_server"
    elif engine == "wikibase":
        mode = "sparql_endpoint"
    elif "api_mediawiki" in source_types:
        if farm in ("wikimedia", "wikipedias", "wiktionaries", "wikisources", "wikibooks", "wikiquotes", "wikinews", "wikivoyage", "wikiversity", "wmspecials"):
            mode = "official_dump"
        else:
            mode = "mediawiki_api_polite"
    elif "api_rest" in source_types:
        mode = "rest_api"
    else:
        mode = "catalog_only" if tier == 3 else "polite_web_crawl"

    profile = {
        "preferred_channel": mode,
        "fallback_ladder": [],
        "recommended_rps": 0.5 if farm == "independent" else 1.0,
        "use_maxlag": engine in ("mediawiki", "wikibase"),
        "maxlag_seconds": 5 if engine in ("mediawiki", "wikibase") else None,
        "batch_titles_per_req": 50 if engine in ("mediawiki", "wikibase") else None,
        "require_descriptive_ua": True,
        "probed_live": False,
        "notes": "",
    }
    ladder = []
    for cand in ("hf_dataset", "official_dump", "kiwix_zim", "ia_wikiteam", "mcp_server", "api_rest", "api_mediawiki", "api_sparql"):
        if cand in source_types:
            ladder.append(cand)
    profile["fallback_ladder"] = ladder

    if farm == "miraheze":
        profile["notes"] = "Use Miraheze monthly Internet Archive dumps or Special:DataDump before hitting live API; volunteer-funded non-profit cluster."
    elif farm in ("wikia", "fandom"):
        profile["notes"] = "Prefer nyuuzyou/fandom or common-pile/wikiteam dumps or check if superseded by an independent wiki via IndieWikiBuddy; avoid live scraping."
    elif farm == "wikimedia" or farm in ("wikipedias", "wiktionaries", "wikisources", "wikibooks", "wikiquotes", "wikinews", "wikivoyage", "wikiversity", "wmspecials"):
        profile["notes"] = "Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync."
    elif engine == "wikibase":
        profile["notes"] = "Use Wikibase Cloud SPARQL/Special:EntityData with polite rate limiting; small community-operated instances."
    elif tier == 3:
        profile["notes"] = "Tier 3 copyrighted/unknown license: do not bulk-mirror into Tier 1; track cultural snapshots and monitor for license change or PD horizon."

    return mode, profile


def build_all():
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    wikis: dict[str, dict] = {}
    sources_map: dict[str, list[tuple]] = {}
    aliases_map: dict[str, tuple[str, str]] = {}
    meta_counts: dict[str, int] = {}

    def add_source(wid: str, stype: str, url: str, label: str = "", fmt: str = "", sdate: str = "", size_b: int = 0, notes: str = ""):
        if not url:
            return
        lst = sources_map.setdefault(wid, [])
        key = (stype, url)
        for existing in lst:
            if (existing[0], existing[1]) == key:
                return
        lst.append((stype, url, label, fmt, sdate, size_b, notes))

    def ensure_wiki(wid: str, defaults: dict) -> dict:
        if wid not in wikis:
            base = {
                "wiki_id": wid,
                "canonical_name": defaults.get("canonical_name") or wid,
                "canonical_url": defaults.get("canonical_url") or f"https://{wid}/",
                "host": defaults.get("host") or wid,
                "project_kind": defaults.get("project_kind") or "wiki",
                "engine": defaults.get("engine") or "unknown",
                "engine_version": defaults.get("engine_version") or "",
                "farm": defaults.get("farm") or "independent",
                "language": defaults.get("language") or "",
                "topic": defaults.get("topic") or "",
                "tier": defaults.get("tier", 3),
                "license_spdx": defaults.get("license_spdx") or "Unknown",
                "license_raw": defaults.get("license_raw") or "",
                "license_confidence": defaults.get("license_confidence") or "unknown",
                "good_pages": defaults.get("good_pages", 0),
                "total_pages": defaults.get("total_pages", 0),
                "edits": defaults.get("edits", 0),
                "files_count": defaults.get("files_count", 0),
                "users_count": defaults.get("users_count", 0),
                "active_users": defaults.get("active_users", 0),
                "admins_count": defaults.get("admins_count", 0),
                "stub_ratio": defaults.get("stub_ratio", 0.0),
                "http_status": defaults.get("http_status", 0),
                "last_polled_at": defaults.get("last_polled_at") or "",
                "wikidata_qid": defaults.get("wikidata_qid") or "",
                "canonical_fork_of": defaults.get("canonical_fork_of") or "",
                "superseded_by": defaults.get("superseded_by") or "",
                "pd_horizon_notes": defaults.get("pd_horizon_notes") or "",
                "estimated_pd_year": defaults.get("estimated_pd_year"),
                "cultural_snapshot_status": defaults.get("cultural_snapshot_status") or "unknown",
                "integration_readiness": defaults.get("integration_readiness") or "unknown",
            }
            wikis[wid] = base
            add_source(wid, "live_web", base["canonical_url"], "Live website", "html")
        return wikis[wid]

    # ------------------------------------------------------------------
    # 1. Fetch ALL 27 WikiStats 2.2 CSV tables in parallel
    # ------------------------------------------------------------------
    print("[1/7] Fetching all 27 WikiStats 2.2 CSV tables...", flush=True)
    ws_data: dict[str, str] = {}

    def fetch_ws(tbl: str):
        url = f"https://wikistats.wmcloud.org/api.php?action=dump&table={tbl}&format=csv"
        return tbl, fetch_cached(url, f"wikistats_{tbl}.csv")

    with ThreadPoolExecutor(max_workers=8) as ex:
        futs = [ex.submit(fetch_ws, t) for t in WIKISTATS_TABLES]
        for fut in as_completed(futs):
            try:
                tbl, text = fut.result()
                ws_data[tbl] = text
            except Exception as e:
                print(f"  WARN wikistats fetch failed: {e}", file=sys.stderr)

    ws_total_rows = 0
    wikimedia_tables = {"wikipedias", "wiktionaries", "wikiquotes", "wikibooks", "wikinews", "wikisources", "wikivoyage", "wikiversity", "wmspecials"}
    for tbl in WIKISTATS_TABLES:
        raw_csv = ws_data.get(tbl, "")
        if not raw_csv or raw_csv.startswith("table name"):
            continue
        reader = csv.DictReader(io.StringIO(raw_csv))
        t_count = 0
        for row in reader:
            t_count += 1
            ws_total_rows += 1
            server = row.get("si_server") or row.get("si_servername") or row.get("mainurl") or row.get("si_base") or row.get("statsurl") or ""
            prefix = (row.get("prefix") or "").strip()
            if not server and prefix:
                if tbl == "wikipedias":
                    server = f"https://{prefix}.wikipedia.org"
                elif tbl == "wiktionaries":
                    server = f"https://{prefix}.wiktionary.org"
                elif tbl == "wikiquotes":
                    server = f"https://{prefix}.wikiquote.org"
                elif tbl == "wikibooks":
                    server = f"https://{prefix}.wikibooks.org"
                elif tbl == "wikinews":
                    server = f"https://{prefix}.wikinews.org"
                elif tbl == "wikisources":
                    server = f"https://{prefix}.wikisource.org"
                elif tbl == "wikivoyage":
                    server = f"https://{prefix}.wikivoyage.org"
                elif tbl == "wikiversity":
                    server = f"https://{prefix}.wikiversity.org"
                elif tbl == "miraheze":
                    server = f"https://{prefix}.miraheze.org"
                elif tbl == "wikia":
                    server = f"https://{prefix}.fandom.com"
                elif tbl == "wikigg":
                    server = f"https://{prefix}.wiki.gg"
                elif tbl == "shoutwiki":
                    server = f"https://{prefix}.shoutwiki.com"
                elif tbl == "editthis":
                    server = f"https://editthis.info/{prefix}"
                elif tbl == "neoseeker":
                    server = f"https://{prefix}.neoseeker.com"
                elif tbl == "wikitravel":
                    server = f"https://wikitravel.org/{prefix}"
                elif tbl == "opensuse":
                    server = f"https://{prefix}.opensuse.org"
                elif tbl == "scoutwiki":
                    server = f"https://{prefix}.scoutwiki.org"
                elif tbl == "anarchopedias":
                    server = f"https://{prefix}.anarchopedia.org"
                elif tbl == "rodovid":
                    server = f"https://{prefix}.rodovid.org"
                elif tbl == "wikifur":
                    server = f"https://{prefix}.wikifur.com"
                elif tbl == "metapedias":
                    server = f"https://{prefix}.metapedia.org"
            host = normalize_host(server)
            if not host:
                continue
            wid = host
            if tbl == "editthis" and prefix:
                wid = f"editthis.info/{prefix}"
            elif tbl == "sourceforge" and prefix:
                wid = f"sourceforge.net/p/{prefix}/wiki"

            canon_url = row.get("si_base") or (f"https:{server}" if server.startswith("//") else (server if server.startswith("http") else f"https://{wid}/"))
            sitename = (row.get("si_sitename") or row.get("name") or row.get("lang") or prefix or wid).strip()
            if tbl in wikimedia_tables and row.get("lang") and sitename in ("Wikipedia", "Wiktionary", "Wikiquote", "Wikibooks", "Wikinews", "Wikisource", "Wikivoyage", "Wikiversity"):
                sitename = f"{row['lang']} {sitename}"

            farm = "wikimedia" if tbl in wikimedia_tables else ("fandom" if tbl == "wikia" else ("independent" if tbl == "mediawikis" else tbl))
            si_rights = (row.get("si_rights") or "").strip()

            # License determination priority: explicit host override > si_rights > farm default
            if host in HOST_LICENSE_OVERRIDES:
                tier, spdx, conf = HOST_LICENSE_OVERRIDES[host]
            else:
                parsed_lic = classify_license_text(si_rights)
                if parsed_lic:
                    tier, spdx, conf = parsed_lic
                else:
                    tier, spdx, conf = FARM_LICENSE_DEFAULTS.get(tbl, (3, "Unknown", "unknown"))

            w = ensure_wiki(wid, {
                "canonical_name": sitename,
                "canonical_url": canon_url,
                "host": host,
                "project_kind": "wiki",
                "engine": "mediawiki",
                "engine_version": (row.get("si_generator") or row.get("version") or "").strip(),
                "farm": farm,
                "language": (row.get("si_lang") or row.get("prefix") if tbl in wikimedia_tables else (row.get("si_lang") or row.get("lang") or "")).strip(),
                "tier": tier,
                "license_spdx": spdx,
                "license_raw": si_rights,
                "license_confidence": conf,
                "good_pages": parse_int(row.get("good")),
                "total_pages": parse_int(row.get("total")),
                "edits": parse_int(row.get("edits")),
                "files_count": parse_int(row.get("images")),
                "users_count": parse_int(row.get("users")),
                "active_users": parse_int(row.get("activeusers")),
                "admins_count": parse_int(row.get("admins")),
                "stub_ratio": parse_float(row.get("ratio")),
                "http_status": parse_int(row.get("http")),
                "last_polled_at": (row.get("ts") or "").strip(),
                "integration_readiness": "drop_in_mediawiki_xml",
                "cultural_snapshot_status": "full_dump" if farm in ("wikimedia", "miraheze") else ("partial_warc" if farm == "fandom" else "unknown"),
            })
            # Keep richest stats if already seen
            if parse_int(row.get("good")) > w["good_pages"]:
                w["good_pages"] = parse_int(row.get("good"))
                w["total_pages"] = parse_int(row.get("total"))
                w["edits"] = parse_int(row.get("edits"))

            # Add API endpoint & dump source links
            scriptpath = (row.get("si_scriptpath") or "").strip()
            statsurl = (row.get("statsurl") or "").strip()
            if statsurl and "api.php" in statsurl:
                api_url = statsurl.split("?")[0]
            elif scriptpath:
                base_srv = f"https://{host.split('/')[0]}"
                api_url = f"{base_srv}{scriptpath}/api.php"
            else:
                api_url = f"https://{wid}/api.php" if farm == "fandom" else f"https://{wid}/w/api.php"
            add_source(wid, "api_mediawiki", api_url, "MediaWiki Action API", "api_json")
            add_source(wid, "registry_ref", f"https://wikistats.wmcloud.org/display.php?t={tbl}", f"WikiStats table: {tbl}", "csv")

            # Attach known farm/official dump & HF dataset sources
            wikiid_mw = (row.get("si_wikiid") or "").strip()
            if farm == "wikimedia" and wikiid_mw:
                add_source(wid, "official_dump", f"https://dumps.wikimedia.org/{wikiid_mw}/latest/", "Wikimedia Official XML Dumps", "mediawiki_xml_bz2")
                add_source(wid, "mcp_server", "https://github.com/metasj/wiki-mcp", "wiki-mcp Wikimedia gateway", "mcp")
                if tbl == "wikipedias":
                    add_source(wid, "hf_dataset", "https://huggingface.co/datasets/wikimedia/wikipedia", "wikimedia/wikipedia (HF)", "parquet")
                    add_source(wid, "hf_dataset", "https://huggingface.co/datasets/HuggingFaceFW/finewiki", "HuggingFaceFW/finewiki (HF)", "parquet")
                    if wikiid_mw in ("enwiki", "frwiki"):
                        add_source(wid, "hf_dataset", "https://huggingface.co/datasets/wikimedia/structured-wikipedia", "wikimedia/structured-wikipedia (Enterprise Parquet)", "parquet")
                elif tbl == "wikisources":
                    add_source(wid, "hf_dataset", "https://huggingface.co/datasets/wikimedia/wikisource", "wikimedia/wikisource (HF)", "parquet")
                elif tbl == "wiktionaries":
                    add_source(wid, "hf_dataset", "https://huggingface.co/datasets/wave101828228/Kaikki-Wiktionary-Ultimate-SQLite", "Kaikki Wiktionary Ultimate SQLite (HF)", "sqlite")
            elif farm == "miraheze" and wikiid_mw:
                add_source(wid, "official_dump", f"https://archive.org/search?query=subject%3A%22Miraheze%22+AND+%22{wikiid_mw}%22", "Miraheze Monthly IA Dumps", "mediawiki_xml_gz")
                add_source(wid, "official_dump", f"https://{host}/wiki/Special:DataDump", "Miraheze Special:DataDump", "mediawiki_xml_gz")
            elif farm == "fandom":
                add_source(wid, "hf_dataset", "https://huggingface.co/datasets/nyuuzyou/fandom", "nyuuzyou/fandom (7M pages, CC BY-SA 3.0)", "parquet")
                add_source(wid, "hf_dataset", "https://huggingface.co/datasets/common-pile/wikiteam", "common-pile/wikiteam (Open Def 2.1)", "jsonl_gz")
                add_source(wid, "ia_wikiteam", f"https://archive.org/search?query=collection%3Awikiteam+AND+originalurl%3A*{urllib.parse.quote(host.split('/')[0])}*", "Internet Archive WikiTeam lookup", "mediawiki_xml_zst")
        meta_counts[f"wikistats_{tbl}"] = t_count
    print(f"  Loaded {ws_total_rows:,} WikiStats rows -> {len(wikis):,} unique wikis", flush=True)

    # ------------------------------------------------------------------
    # 1B. Crosscheck & Merge WikiTeam Farm Lists + IA Telepedia/SkyWiki
    # ------------------------------------------------------------------
    print("[1B/7] Merging WikiTeam farm lists (ShoutWiki, Wikkii, Wiki-Site, EditThis, Wikidot, DokuWiki) + IA Telepedia/SkyWiki...", flush=True)
    wt_lists = [
        ("shoutwiki", "listsofwikis/mediawiki/shoutwiki.com", "mediawiki", 1, "CC-BY-SA-3.0", "farm_default", 200, "full_dump"),
        ("editthis",  "listsofwikis/mediawiki/editthis.info", "mediawiki", 1, "GFDL-1.2-or-later", "farm_default", 892, "full_dump"),
        ("wikkii",    "listsofwikis/mediawiki/wikkii.com",    "mediawiki", 1, "CC-BY-SA-3.0", "farm_default", 410, "partial_warc"),
        ("wiki-site", "listsofwikis/mediawiki/wiki-site.com", "mediawiki", 1, "CC-BY-SA-3.0", "inferred", 525, "partial_warc"),
        ("neoseeker", "listsofwikis/mediawiki/neoseeker.com", "mediawiki", 2, "CC-BY-NC-SA-3.0", "farm_default", 200, "full_dump"),
        ("wikidot",   "listsofwikis/wikidot/wikidot-spider.txt", "wikidot", 3, "Unknown", "unknown", 200, "wayback_only"),
        ("dokuwiki",  "listsofwikis/dokuwiki/dokuinstall.txt",   "dokuwiki", 3, "Unknown", "unknown", 0, "partial_warc"),
    ]
    for farm_name, rel_path, engine_name, def_tier, def_spdx, def_conf, def_http, snap_st in wt_lists:
        try:
            txt = fetch_cached(
                f"https://raw.githubusercontent.com/WikiTeam/wikiteam/master/{rel_path}",
                f"wikiteam_{farm_name}.txt",
            )
            added_cnt = 0
            for raw_line in txt.splitlines():
                line = raw_line.strip()
                if not line or line.startswith("#"):
                    continue
                if " " in line:
                    line = line.split()[0]
                # Preserve editthis subpath
                if farm_name == "editthis" and "editthis.info/" in line:
                    sub = line.split("editthis.info/", 1)[1].strip("/").split("/")[0]
                    if not sub:
                        continue
                    wid = f"editthis.info/{sub}"
                    host = "editthis.info"
                    canon_url = f"http://www.editthis.info/{sub}"
                else:
                    host = normalize_host(line)
                    if not host or "." not in host:
                        continue
                    wid = host
                    canon_url = f"https://{host}/" if not line.startswith("http") else line.split("/api.php")[0].split("/w/api.php")[0]

                if host in HOST_LICENSE_OVERRIDES:
                    t_tier, t_spdx, t_conf = HOST_LICENSE_OVERRIDES[host]
                else:
                    t_tier, t_spdx, t_conf = def_tier, def_spdx, def_conf

                existed = wid in wikis
                w = ensure_wiki(wid, {
                    "canonical_name": wid.split(".")[0] if farm_name in ("shoutwiki", "wikkii", "wiki-site", "wikidot") else wid,
                    "canonical_url": canon_url,
                    "host": host,
                    "engine": engine_name,
                    "farm": farm_name if farm_name != "dokuwiki" else "independent",
                    "tier": t_tier,
                    "license_spdx": t_spdx,
                    "license_confidence": t_conf,
                    "http_status": def_http,
                    "cultural_snapshot_status": snap_st,
                    "integration_readiness": "drop_in_mediawiki_xml" if engine_name == "mediawiki" else "custom_parser_needed",
                })
                if not existed:
                    added_cnt += 1
                add_source(wid, "registry_ref", f"https://github.com/WikiTeam/wikiteam/blob/master/{rel_path}", f"WikiTeam list: {farm_name}", "txt")
                if engine_name == "mediawiki" and "api.php" in line:
                    add_source(wid, "api_mediawiki", line, "MediaWiki Action API (WikiTeam)", "api_json")
                if farm_name in ("shoutwiki", "wikkii", "editthis", "neoseeker"):
                    add_source(wid, "ia_wikiteam", f"https://archive.org/search?query=collection%3Awikiteam+AND+originalurl%3A*{urllib.parse.quote(wid)}*", f"IA WikiTeam ({farm_name})", "mediawiki_xml_zst")
            meta_counts[f"wikiteam_list_{farm_name}"] = added_cnt
        except Exception as e:
            print(f"  WARN WikiTeam list {farm_name} failed: {e}", file=sys.stderr)

    # Pull Telepedia & SkyWiki archived wiki rosters directly from Internet Archive collection:wikiteam
    for farm_name, dom, def_http in [
        ("telepedia", "telepedia.net", 200),
        ("skywiki",   "skywiki.org",   410),
    ]:
        try:
            ia_url = (
                f"https://archive.org/advancedsearch.php?q=collection%3Awikiteam+AND+originalurl%3A*{dom}*"
                f"&fl[]=identifier,originalurl,addeddate&sort[]=addeddate+desc&rows=500&output=json"
            )
            docs = json.loads(fetch_cached(ia_url, f"ia_{farm_name}.json")).get("response", {}).get("docs", [])
            seen_f = 0
            for d in docs:
                orig = d.get("originalurl") or ""
                if isinstance(orig, list):
                    orig = orig[0] if orig else ""
                host = normalize_host(orig)
                if not host or not host.endswith(dom):
                    continue
                if host not in wikis:
                    seen_f += 1
                w = ensure_wiki(host, {
                    "canonical_name": host.replace(f".{dom}", "").replace("-", " ").title() + f" ({farm_name.title()})",
                    "canonical_url": f"https://{host}/",
                    "host": host,
                    "engine": "mediawiki",
                    "farm": farm_name,
                    "tier": 1,
                    "license_spdx": "CC-BY-SA-4.0",
                    "license_confidence": "farm_default",
                    "http_status": def_http,
                    "cultural_snapshot_status": "full_dump",
                    "integration_readiness": "drop_in_mediawiki_xml",
                })
                ident = d.get("identifier", "")
                if ident:
                    add_source(host, "ia_wikiteam", f"https://archive.org/details/{ident}", f"IA WikiTeam dump ({ident})", "mediawiki_xml_zst", (d.get("addeddate") or "")[:10])
                if orig and "api.php" in orig:
                    add_source(host, "api_mediawiki", orig, "MediaWiki Action API", "api_json")
            meta_counts[f"ia_{farm_name}_added"] = seen_f
        except Exception as e:
            print(f"  WARN IA {farm_name} failed: {e}", file=sys.stderr)
    print(f"  After WikiTeam/IA farm merge: {len(wikis):,} unique wikis", flush=True)

    # ------------------------------------------------------------------
    # 2. Indie Wiki Buddy (canonical independent forks + Fandom links)
    # ------------------------------------------------------------------
    print("[2/7] Merging Indie Wiki Buddy (indie-wiki-buddy-data)...", flush=True)
    iwb_raw = fetch_cached(
        "https://raw.githubusercontent.com/IndieWikiBuddy/indie-wiki-buddy-data/dist/v1/all-data.json",
        "indie_wiki_buddy.json",
    )
    iwb = json.loads(iwb_raw)
    iwb_sites = iwb.get("sites", [])
    iwb_merged = 0
    for site in iwb_sites:
        dest_host = normalize_host(site.get("destination_base_url", ""))
        if not dest_host:
            continue
        iwb_merged += 1
        dest_farm = (site.get("destination_host") or "independent").lower().replace(".", "")
        if dest_farm in ("wikigg", "wiki.gg"):
            dest_farm = "wikigg"
        elif "miraheze" in dest_farm:
            dest_farm = "miraheze"
        elif dest_farm == "":
            dest_farm = "independent"

        # Default license for indie forks: most forked from CC BY-SA 3.0 Fandom wikis (inherits CC BY-SA!)
        if dest_host in HOST_LICENSE_OVERRIDES:
            tier, spdx, conf = HOST_LICENSE_OVERRIDES[dest_host]
        elif dest_host in wikis and wikis[dest_host]["license_confidence"] != "unknown":
            tier, spdx, conf = wikis[dest_host]["tier"], wikis[dest_host]["license_spdx"], wikis[dest_host]["license_confidence"]
        else:
            tier, spdx, conf = (1, "CC-BY-SA-3.0", "inferred")  # Fandom fork inheritance; verify via live prober!

        dest_url = f"https://{site['destination_base_url']}{site.get('destination_content_path', '/wiki/')}{site.get('destination_main_page', '')}"
        w = ensure_wiki(dest_host, {
            "canonical_name": site.get("destination") or dest_host,
            "canonical_url": dest_url,
            "host": dest_host,
            "engine": site.get("destination_platform") or "mediawiki",
            "farm": dest_farm,
            "language": site.get("language") or "en",
            "topic": "Independent community wiki (Indie Wiki Buddy verified)",
            "tier": tier,
            "license_spdx": spdx,
            "license_confidence": conf,
            "integration_readiness": "drop_in_mediawiki_xml" if (site.get("destination_platform") == "mediawiki") else "custom_parser_needed",
        })
        if w["license_confidence"] == "unknown":
            w["tier"], w["license_spdx"], w["license_confidence"] = tier, spdx, conf
        add_source(dest_host, "registry_ref", "https://github.com/IndieWikiBuddy/indie-wiki-buddy-data", f"Indie Wiki Buddy ({site.get('id')})", "json")
        if site.get("destination_platform") == "mediawiki":
            spath = site.get("destination_search_path", "/w/index.php").replace("index.php", "api.php")
            add_source(dest_host, "api_mediawiki", f"https://{dest_host.split('/')[0]}{spath}", "MediaWiki Action API", "api_json")

        origin_hosts = []
        for orig in site.get("origins", []):
            ohost = normalize_host(orig.get("origin_base_url", ""))
            if not ohost:
                continue
            origin_hosts.append(ohost)
            aliases_map[ohost] = (dest_host, "fork_origin")
            add_source(dest_host, "fork_origin", f"https://{orig['origin_base_url']}", f"Superseded origin: {orig.get('origin', ohost)}", "html")
            if ohost in wikis:
                wikis[ohost]["superseded_by"] = dest_host
                add_source(ohost, "fork_destination", dest_url, f"Active independent successor: {w['canonical_name']}", "html")
        if origin_hosts:
            existing_origins = json.loads(w["canonical_fork_of"]) if w["canonical_fork_of"] else []
            w["canonical_fork_of"] = json.dumps(sorted(set(existing_origins + origin_hosts)))
    meta_counts["indie_wiki_buddy"] = iwb_merged
    print(f"  Merged {iwb_merged} Indie Wiki Buddy indie canonical entries", flush=True)

    # ------------------------------------------------------------------
    # 3. Markus-Rost mediawiki-projects-list
    # ------------------------------------------------------------------
    print("[3/7] Merging Markus-Rost mediawiki-projects-list...", flush=True)
    mwpl = json.loads(fetch_cached(
        "https://raw.githubusercontent.com/Markus-Rost/mediawiki-projects-list/master/projects.json",
        "mediawiki_projects_list.json",
    ))
    mwpl_count = 0
    for proj in mwpl.get("wikiProjects", []):
        name = normalize_host(proj.get("name", ""))
        if not name or "*" in name:
            continue
        mwpl_count += 1
        if name in wikis:
            add_source(name, "registry_ref", "https://github.com/Markus-Rost/mediawiki-projects-list", f"mediawiki-projects-list ({proj.get('wikiFarm', 'standalone')})", "json")
            if proj.get("scriptPath"):
                add_source(name, "api_mediawiki", f"https://{name}{proj['scriptPath']}api.php", "MediaWiki API (MWProjectsList)", "api_json")
    meta_counts["mediawiki_projects_list"] = mwpl_count
    print(f"  Cross-linked {mwpl_count} MediaWiki project specs", flush=True)

    # ------------------------------------------------------------------
    # 4. Wikibase Cloud Discovery API (all active Wikibases!)
    # ------------------------------------------------------------------
    print("[4/7] Fetching Wikibase Cloud Discovery instances...", flush=True)
    wb_count = 0
    try:
        first = json.loads(fetch_cached(
            "https://www.wikibase.cloud/api/wiki?sort=pages&direction=desc&is_active=1&page=1&per_page=100",
            "wikibase_cloud_p1.json",
        ))
        last_page = first.get("meta", {}).get("last_page", 1)
        all_wb = list(first.get("data", []))

        def fetch_wb_page(pg: int):
            u = f"https://www.wikibase.cloud/api/wiki?sort=pages&direction=desc&is_active=1&page={pg}&per_page=100"
            return json.loads(fetch_cached(u, f"wikibase_cloud_p{pg}.json")).get("data", [])

        with ThreadPoolExecutor(max_workers=6) as ex:
            futs = [ex.submit(fetch_wb_page, p) for p in range(2, last_page + 1)]
            for fut in as_completed(futs):
                try:
                    all_wb.extend(fut.result())
                except Exception as e:
                    print(f"  WARN wikibase page failed: {e}", file=sys.stderr)

        for wb in all_wb:
            domain = normalize_host(wb.get("domain", ""))
            if not domain:
                continue
            wb_count += 1
            stats = wb.get("wiki_site_stats") or {}
            pages = parse_int(stats.get("pages"))
            edits = parse_int(stats.get("edits"))
            users = parse_int(stats.get("users"))
            active = parse_int(stats.get("activeusers"))
            # Wikibase Cloud public instances default to CC0 for structured data (Wikibase terms)
            w = ensure_wiki(domain, {
                "canonical_name": (wb.get("sitename") or domain).strip(),
                "canonical_url": f"https://{domain}/",
                "host": domain,
                "project_kind": "wikibase",
                "engine": "wikibase",
                "farm": "wikibase_cloud",
                "language": "",
                "topic": (wb.get("description") or "Wikibase Cloud knowledge graph")[:240],
                "tier": 1,
                "license_spdx": "CC0-1.0",
                "license_raw": "Wikibase Cloud default CC0 (verify per instance)",
                "license_confidence": "farm_default",
                "good_pages": pages,
                "total_pages": pages,
                "edits": edits,
                "users_count": users,
                "active_users": active,
                "http_status": 200,
                "integration_readiness": "structured_api_export",
                "cultural_snapshot_status": "none_known",
            })
            add_source(domain, "api_mediawiki", f"https://{domain}/w/api.php", "Wikibase MediaWiki API", "api_json")
            add_source(domain, "api_sparql", f"https://{domain}/query/sparql", "Wikibase Cloud SPARQL endpoint", "sparql")
            add_source(domain, "registry_ref", "https://www.wikibase.cloud/discovery", "Wikibase Cloud Discovery", "json")
    except Exception as e:
        print(f"  WARN Wikibase Cloud fetch failed: {e}", file=sys.stderr)
    meta_counts["wikibase_cloud"] = wb_count
    print(f"  Loaded {wb_count:,} active Wikibase Cloud instances", flush=True)

    # ------------------------------------------------------------------
    # 5. Kiwix OPDS v2 Catalog (link pre-compressed ZIM snapshots!)
    # ------------------------------------------------------------------
    print("[5/7] Fetching Kiwix OPDS v2 catalog (wiki ZIMs)...", flush=True)
    kiwix_matched = 0
    kiwix_total = 0
    try:
        # Fetch in batches of 500 across the ~3,700 OPDS entries
        ns = {
            "atom": "http://www.w3.org/2005/Atom",
            "opds": "https://specs.opds.io/opds-1.2",
            "dc": "http://purl.org/dc/terms/",
        }
        start = 0
        count = 500
        total_res = 4000
        while start < total_res:
            xml_txt = fetch_cached(
                f"https://opds.library.kiwix.org/catalog/v2/entries?start={start}&count={count}",
                f"kiwix_opds_{start}.xml",
            )
            root = ET.fromstring(xml_txt)
            tr_el = root.find("{http://a9.com/-/spec/opensearch/1.1/}totalResults")
            if tr_el is not None and tr_el.text:
                total_res = int(tr_el.text)
            entries = root.findall("atom:entry", ns)
            if not entries:
                break
            for ent in entries:
                kiwix_total += 1
                name_el = ent.find("atom:name", ns)
                if name_el is None:
                    name_el = ent.find("atom:title", ns)
                zname = (name_el.text or "").strip() if name_el is not None else ""
                flav_el = ent.find("atom:flavour", ns)
                flav = (flav_el.text or "").strip() if flav_el is not None else ""
                updated_el = ent.find("atom:updated", ns)
                sdate = (updated_el.text or "")[:10] if updated_el is not None else ""
                acq_url = ""
                acq_size = 0
                for lnk in ent.findall("atom:link", ns):
                    if lnk.attrib.get("type") == "application/x-zim" or lnk.attrib.get("rel") == "http://opds-spec.org/acquisition/open-access":
                        acq_url = lnk.attrib.get("href", "")
                        acq_size = parse_int(lnk.attrib.get("length", 0))
                        break
                if not acq_url:
                    continue
                label_z = f"Kiwix ZIM: {zname}" + (f" ({flav})" if flav else "")
                # Match Wikimedia ZIMs (e.g. wikipedia_en_all, wikivoyage_it_all)
                m = re.match(r"^(wikipedia|wiktionary|wikiquote|wikibooks|wikinews|wikisource|wikivoyage|wikiversity)_([a-z0-9_-]+)_all(?:_|$)", zname)
                if m:
                    proj, lcode = m.group(1), m.group(2).replace("_", "-")
                    cand = f"{lcode}.{proj}.org"
                    if cand in wikis:
                        add_source(cand, "kiwix_zim", acq_url, label_z, "zim", sdate, acq_size)
                        wikis[cand]["cultural_snapshot_status"] = "full_dump"
                        kiwix_matched += 1
                elif "appropedia" in zname.lower() and "appropedia.org" in wikis:
                    add_source("appropedia.org", "kiwix_zim", acq_url, label_z, "zim", sdate, acq_size)
                    kiwix_matched += 1
                elif "archlinux" in zname.lower() and "wiki.archlinux.org" in wikis:
                    add_source("wiki.archlinux.org", "kiwix_zim", acq_url, label_z, "zim", sdate, acq_size)
                    kiwix_matched += 1
                elif "vikidia" in zname.lower():
                    m2 = re.match(r"^vikidia_([a-z]+)_", zname)
                    if m2:
                        cand = f"{m2.group(1)}.vikidia.org"
                        if cand in wikis:
                            add_source(cand, "kiwix_zim", acq_url, label_z, "zim", sdate, acq_size)
                            kiwix_matched += 1
                elif "stackexchange" in zname.lower() or zname.endswith(".stackexchange.com_en_all"):
                    if "stackexchange.com" in wikis:
                        add_source("stackexchange.com", "kiwix_zim", acq_url, label_z, "zim", sdate, acq_size)
                        kiwix_matched += 1
            start += count
    except Exception as e:
        print(f"  WARN Kiwix OPDS failed: {e}", file=sys.stderr)
    meta_counts["kiwix_opds_total"] = kiwix_total
    meta_counts["kiwix_opds_matched"] = kiwix_matched
    print(f"  Scanned {kiwix_total:,} Kiwix OPDS entries, matched {kiwix_matched:,} wiki ZIMs", flush=True)

    # ------------------------------------------------------------------
    # 6. Curated Multi-Engine Wikis & Tier 3 Major Knowledge Projects
    # ------------------------------------------------------------------
    print("[6/7] Merging curated Tier 1/2/3 collaborative knowledge projects...", flush=True)
    for proj in CURATED_KNOWLEDGE_PROJECTS:
        wid = proj["wiki_id"]
        w = ensure_wiki(wid, proj)
        # Apply authoritative curated fields
        for k in ("canonical_name", "project_kind", "engine", "topic", "tier", "license_spdx", "license_raw", "license_confidence", "wikidata_qid", "pd_horizon_notes", "estimated_pd_year", "cultural_snapshot_status", "integration_readiness"):
            if proj.get(k) not in (None, ""):
                w[k] = proj[k]
        if proj.get("good_pages", 0) > w["good_pages"]:
            w["good_pages"] = proj["good_pages"]
            w["total_pages"] = proj.get("total_pages", proj["good_pages"])
        if proj.get("files_count", 0) > w["files_count"]:
            w["files_count"] = proj["files_count"]
        for stype, url, label, fmt in proj.get("sources", []):
            add_source(wid, stype, url, label, fmt)
    meta_counts["curated_projects"] = len(CURATED_KNOWLEDGE_PROJECTS)

    # Apply verified ShoutWiki siteinfo sweep (IA siteinfo.json + polite live sample) if available
    sw_sweep_path = DATA_DIR / "shoutwiki_siteinfo_sweep.json"
    if sw_sweep_path.exists():
        try:
            sw_data = json.loads(sw_sweep_path.read_text(encoding="utf-8"))
            sw_applied = 0
            for r in sw_data.get("results", []):
                if not r.get("ok") or not r.get("classified"):
                    continue
                host = r["host"].lower()
                w = ensure_wiki(host, {
                    "canonical_name": r.get("sitename") or host.split(".")[0],
                    "canonical_url": f"https://{host}/",
                    "host": host, "farm": "shoutwiki", "engine": "mediawiki",
                })
                w["tier"] = r["classified"]["tier"]
                w["license_spdx"] = r["classified"]["spdx"]
                w["license_raw"] = r.get("rights_text") or r.get("rights_url") or w.get("license_raw", "")
                w["license_confidence"] = "verified_api"
                if r.get("sitename"):
                    w["canonical_name"] = r["sitename"]
                if r.get("lang"):
                    w["language"] = r["lang"]
                if r.get("generator"):
                    w["engine_version"] = r["generator"]
                if r.get("articles", 0) > w.get("good_pages", 0):
                    w["good_pages"] = r["articles"]
                if r.get("pages", 0) > w.get("total_pages", 0):
                    w["total_pages"] = r["pages"]
                if r.get("edits", 0) > w.get("edits", 0):
                    w["edits"] = r["edits"]
                if r.get("images", 0) > w.get("files_count", 0):
                    w["files_count"] = r["images"]
                if r.get("ia_identifier"):
                    add_source(host, "ia_wikiteam", f"https://archive.org/details/{r['ia_identifier']}", f"IA WikiTeam snapshot ({r.get('ia_date', '')})", "xml_zst")
                sw_applied += 1
            meta_counts["shoutwiki_siteinfo_verified"] = sw_applied
            print(f"  Applied {sw_applied} verified ShoutWiki siteinfo records (IA + live)", flush=True)
        except Exception as e:
            print(f"  [warn] failed loading {sw_sweep_path.name}: {e}", flush=True)

    # Apply global multi-language / multi-engine discovery passes (data/discovery/pass*.json[.gz])
    disc_dir = DATA_DIR / "discovery"
    if disc_dir.exists():
        disc_files = sorted(list(disc_dir.glob("pass*.json")) + list(disc_dir.glob("pass*.json.gz")))
        seen_stems: set[str] = set()
        for dfp in disc_files:
            stem = dfp.name.removesuffix(".gz").removesuffix(".json")
            if stem in seen_stems:
                continue
            seen_stems.add(stem)
            try:
                if dfp.name.endswith(".gz"):
                    with gzip.open(dfp, "rt", encoding="utf-8") as gz:
                        ddata = json.load(gz)
                else:
                    ddata = json.loads(dfp.read_text(encoding="utf-8"))
                d_new, d_enriched = 0, 0
                for item in ddata.get("entries", []):
                    wid = (item.get("wiki_id") or "").strip().lower()
                    if not wid:
                        continue
                    existed = wid in wikis
                    w = ensure_wiki(wid, {
                        "canonical_name": item.get("canonical_name") or wid,
                        "canonical_url": item.get("canonical_url") or f"https://{item.get('host') or wid}/",
                        "host": item.get("host") or wid,
                        "project_kind": item.get("project_kind") or "wiki",
                        "engine": item.get("engine") or "unknown",
                        "farm": item.get("farm") or "independent",
                        "language": item.get("language") or "",
                        "topic": item.get("topic") or "",
                        "tier": item.get("tier", 3),
                        "license_spdx": item.get("license_spdx") or "Unknown",
                        "license_raw": item.get("license_raw") or "",
                        "license_confidence": item.get("license_confidence") or "unknown",
                    })
                    if existed:
                        d_enriched += 1
                        # Never downgrade a verified/curated license; only upgrade Unknown or apply stronger verification
                        # (Exception: curated_global_blindspots_v03 is our manual audit override, e.g., EcuRed NC-ND / SNL DB-rights)
                        cur_conf = w.get("license_confidence", "unknown")
                        new_conf = item.get("license_confidence", "unknown")
                        conf_rank = {"unknown": 0, "inferred": 1, "farm_default": 2, "curated_list": 3, "verified_api": 4}
                        is_audit_override = item.get("discovered_by") == "curated_global_blindspots_v03"
                        if item.get("license_spdx") not in ("", "Unknown") and (
                            is_audit_override
                            or w.get("license_spdx") in ("", "Unknown")
                            or conf_rank.get(new_conf, 0) > conf_rank.get(cur_conf, 0)
                        ):
                            w["tier"] = int(item["tier"])
                            w["license_spdx"] = item["license_spdx"]
                            if item.get("license_raw"):
                                w["license_raw"] = item["license_raw"]
                            w["license_confidence"] = new_conf
                        if is_audit_override:
                            if item.get("project_kind"):
                                w["project_kind"] = item["project_kind"]
                            if item.get("engine") and item["engine"] != w.get("engine"):
                                w["engine"] = item["engine"]
                                if item["engine"] != "mediawiki":
                                    w["engine_version"] = ""
                                    w["http_status"] = 0
                        elif w.get("engine") in ("", "unknown") and item.get("engine") not in ("", "unknown"):
                            w["engine"] = item["engine"]
                        if not w.get("language") and item.get("language"):
                            w["language"] = item["language"]
                        if not w.get("topic") and item.get("topic"):
                            w["topic"] = item["topic"]
                    else:
                        d_new += 1
                        w["tier"] = int(item.get("tier", 3))
                        w["license_spdx"] = item.get("license_spdx") or "Unknown"
                        w["license_raw"] = item.get("license_raw") or ""
                        w["license_confidence"] = item.get("license_confidence") or "unknown"
                        w["project_kind"] = item.get("project_kind") or "wiki"
                        w["engine"] = item.get("engine") or "unknown"
                        farm_val = item.get("farm") or "independent"
                        w["farm"] = "liquipedia" if farm_val == "liquipedia_net" else farm_val
                        w["language"] = item.get("language") or ""
                        w["topic"] = item.get("topic") or ""
                    if not w.get("wikidata_qid") and item.get("wikidata_qid"):
                        w["wikidata_qid"] = item["wikidata_qid"]
                    if item.get("good_pages", 0) > w.get("good_pages", 0):
                        w["good_pages"] = int(item["good_pages"])
                        w["total_pages"] = max(int(w.get("total_pages", 0)), int(item.get("total_pages", item["good_pages"])))
                    if w.get("cultural_snapshot_status") in ("", "unknown") and item.get("cultural_snapshot_status") not in ("", "unknown"):
                        w["cultural_snapshot_status"] = item["cultural_snapshot_status"]
                    if w.get("integration_readiness") in ("", "unknown") and item.get("integration_readiness") not in ("", "unknown"):
                        w["integration_readiness"] = item["integration_readiness"]
                    if not w.get("pd_horizon_notes") and item.get("pd_horizon_notes"):
                        w["pd_horizon_notes"] = item["pd_horizon_notes"]
                    for s in item.get("sources", []):
                        if len(s) >= 4:
                            sdate = s[4] if len(s) > 4 else ""
                            ssize = int(s[5]) if len(s) > 5 and s[5] else 0
                            snotes = s[6] if len(s) > 6 else ""
                            add_source(wid, s[0], s[1], s[2], s[3], sdate, ssize, snotes)
                stem = dfp.stem
                meta_counts[f"discovery_{stem}_new"] = d_new
                meta_counts[f"discovery_{stem}_enriched"] = d_enriched
                print(f"  Merged {dfp.name}: +{d_new:,} new, {d_enriched:,} enriched", flush=True)
            except Exception as e:
                print(f"  [warn] failed loading {dfp.name}: {e}", flush=True)

    # ------------------------------------------------------------------
    # 7. Compute Endangered Status, Engagement Profiles & Write Shards
    # ------------------------------------------------------------------
    print("[7/7] Scoring endangered status, engagement modes, and writing 3 SQLite shards...", flush=True)
    SHARDS_DIR.mkdir(parents=True, exist_ok=True)
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    schema_sql = SCHEMA_PATH.read_text(encoding="utf-8")

    # Precompute endangered + engagement + fast composite risk+noise score for every wiki
    t_rn0 = time.perf_counter()
    rn_level_counts: Counter = Counter()
    rn_signal_counts: Counter = Counter()
    rn_tier_listed: dict[int, dict[str, int]] = {1: {"default_listed": 0, "suppressed": 0}, 2: {"default_listed": 0, "suppressed": 0}, 3: {"default_listed": 0, "suppressed": 0}}
    for wid, w in wikis.items():
        srcs = sources_map.get(wid, [])
        escore, elevel, ereasons, rprio = compute_endangered(w, srcs)
        w["endangered_score"] = escore
        w["endangered_level"] = elevel
        w["endangered_reasons"] = json.dumps(ereasons)
        w["rescue_priority"] = rprio

        emode, eprof = infer_engagement(w, srcs)
        w["engagement_mode"] = emode
        w["engagement_json"] = json.dumps(eprof)

        rn_score, rn_level, rn_signals, default_listed = evaluate_risk_noise(w)
        w["risk_noise_score"] = rn_score
        w["risk_noise_level"] = rn_level
        w["risk_noise_signals"] = json.dumps(rn_signals)
        w["risk_noise_eval_version"] = RISK_NOISE_EVAL_VERSION
        w["default_listed"] = default_listed
        rn_level_counts[rn_level] += 1
        for sg in rn_signals:
            rn_signal_counts[sg] += 1
        rn_tier_listed[w["tier"]]["default_listed" if default_listed else "suppressed"] += 1

        w["updated_at"] = now_iso

        # Fill default Tier 3 Future-PD notes where blank
        if w["tier"] == 3 and not w["pd_horizon_notes"]:
            if w["license_spdx"] == "Unknown":
                w["pd_horizon_notes"] = "License unverified in WikiStats; run live siteinfo probe (may be eligible for immediate promotion to Tier 1/2!)."
            else:
                w["pd_horizon_notes"] = "Copyrighted; monitor Wayback/Common Crawl/WikiTeam cultural snapshots and re-evaluate upon relicensing or PD expiration."
    rn_elapsed_ms = round((time.perf_counter() - t_rn0) * 1000.0, 1)
    print(
        f"  Evaluated {len(wikis):,} wikis with {RISK_NOISE_EVAL_VERSION} in {rn_elapsed_ms} ms "
        f"(default_listed={sum(v['default_listed'] for v in rn_tier_listed.values()):,}, "
        f"suppressed_longlist={sum(v['suppressed'] for v in rn_tier_listed.values()):,})",
        flush=True,
    )

    def write_shard(db_path: Path, filter_tier: int | None):
        if db_path.exists():
            db_path.unlink()
        conn = sqlite3.connect(str(db_path))
        conn.executescript(schema_sql)
        cur = conn.cursor()
        selected = [w for w in wikis.values() if filter_tier is None or w["tier"] == filter_tier]
        selected.sort(key=lambda x: (-x["default_listed"], -x["good_pages"], x["wiki_id"]))

        cols = [
            "wiki_id", "canonical_name", "canonical_url", "host", "project_kind",
            "engine", "engine_version", "farm", "language", "topic",
            "tier", "license_spdx", "license_raw", "license_confidence",
            "good_pages", "total_pages", "edits", "files_count", "users_count",
            "active_users", "admins_count", "stub_ratio", "http_status", "last_polled_at",
            "wikidata_qid", "canonical_fork_of", "superseded_by",
            "endangered_score", "endangered_level", "endangered_reasons", "rescue_priority",
            "engagement_mode", "engagement_json",
            "risk_noise_score", "risk_noise_level", "risk_noise_signals", "risk_noise_eval_version", "default_listed",
            "pd_horizon_notes", "estimated_pd_year", "cultural_snapshot_status", "integration_readiness",
            "updated_at",
        ]
        q_wiki = f"INSERT INTO wikis ({','.join(cols)}) VALUES ({','.join(['?']*len(cols))})"
        cur.executemany(q_wiki, [[w[c] for c in cols] for w in selected])

        # Only store outbound source URLs for default_listed=1 wikis (do not point people to risky/noisy items)
        listed_ids = {w["wiki_id"] for w in selected if w["default_listed"] == 1}
        selected_ids = {w["wiki_id"] for w in selected}
        src_rows = []
        for wid in listed_ids:
            for stype, url, label, fmt, sdate, size_b, notes in sources_map.get(wid, []):
                src_rows.append((wid, stype, url, label, fmt, sdate, size_b, notes))
        cur.executemany(
            "INSERT OR IGNORE INTO wiki_sources (wiki_id, source_type, url, label, format, snapshot_date, size_bytes, notes) VALUES (?,?,?,?,?,?,?,?)",
            src_rows,
        )

        alias_rows = [(ah, wid, rel) for ah, (wid, rel) in aliases_map.items() if wid in selected_ids]
        cur.executemany("INSERT OR IGNORE INTO wiki_aliases (alias_host, wiki_id, relation) VALUES (?,?,?)", alias_rows)

        # Populate default FTS5 index STRICTLY with default_listed = 1 entries
        cur.execute("""
            INSERT INTO wikis_fts(rowid, wiki_id, canonical_name, host, farm, language, topic, license_spdx, endangered_reasons)
            SELECT rowid, wiki_id, canonical_name, host, farm, language, topic, license_spdx, endangered_reasons
            FROM wikis
            WHERE default_listed = 1
        """)

        meta_rows = [(k, str(v), now_iso) for k, v in meta_counts.items()]
        meta_rows.append(("shard_tier", str(filter_tier if filter_tier is not None else "all"), now_iso))
        meta_rows.append(("wiki_count", str(len(selected)), now_iso))
        meta_rows.append(("default_listed_count", str(len(listed_ids)), now_iso))
        meta_rows.append(("suppressed_longlist_count", str(len(selected) - len(listed_ids)), now_iso))
        meta_rows.append(("source_count", str(len(src_rows)), now_iso))
        meta_rows.append(("risk_noise_eval_version", RISK_NOISE_EVAL_VERSION, now_iso))
        meta_rows.append(("risk_noise_suppress_threshold", str(RISK_NOISE_SUPPRESS_THRESHOLD), now_iso))
        cur.executemany("INSERT OR REPLACE INTO catalog_meta (key, value, updated_at) VALUES (?,?,?)", meta_rows)

        conn.commit()
        conn.execute("VACUUM")
        conn.close()
        return len(selected), len(listed_ids), len(src_rows)

    counts = {}
    for label, f_tier in [("tier1", 1), ("tier2", 2), ("tier3", 3), ("catalog_all", None)]:
        p = SHARDS_DIR / f"{label}.db"
        nw, nl, ns_c = write_shard(p, f_tier)
        counts[label] = {
            "wikis_total": nw,
            "default_listed": nl,
            "suppressed_longlist": nw - nl,
            "sources": ns_c,
            "db_bytes": p.stat().st_size,
        }
        print(f"  Wrote {p.name}: {nl:,} listed + {nw - nl:,} suppressed ({nw:,} total), {ns_c:,} sources ({p.stat().st_size / 1e6:.2f} MB)", flush=True)

    # Summary analytics JSON
    summary = {
        "generated_at": now_iso,
        "upstream_registries": meta_counts,
        "risk_noise_eval": {
            "eval_version": RISK_NOISE_EVAL_VERSION,
            "suppress_threshold": RISK_NOISE_SUPPRESS_THRESHOLD,
            "eval_runtime_ms": rn_elapsed_ms,
            "level_counts": dict(rn_level_counts.most_common()),
            "by_tier": {f"tier{k}": v for k, v in rn_tier_listed.items()},
            "top_signals": dict(rn_signal_counts.most_common(25)),
        },
        "shards": counts,
        "tier1_breakdown_by_farm": {},
        "tier1_totals": {
            "wikis": 0, "default_listed": 0, "suppressed_longlist": 0,
            "good_pages": 0, "total_pages": 0, "files_count": 0, "edits": 0,
            "excluding_superseded_fandom_good_pages": 0,
        },
        "top_endangered_tier1": [],
        "top_tier3_projects": [],
    }
    for w in wikis.values():
        if w["tier"] == 1:
            t = summary["tier1_totals"]
            t["wikis"] += 1
            if w["default_listed"]:
                t["default_listed"] += 1
            else:
                t["suppressed_longlist"] += 1
            t["good_pages"] += w["good_pages"]
            t["total_pages"] += w["total_pages"]
            t["files_count"] += w["files_count"]
            t["edits"] += w["edits"]
            if not w["superseded_by"] and w["default_listed"]:
                t["excluding_superseded_fandom_good_pages"] += w["good_pages"]
            fb = summary["tier1_breakdown_by_farm"].setdefault(
                w["farm"], {"wikis": 0, "default_listed": 0, "suppressed": 0, "good_pages": 0, "total_pages": 0, "files_count": 0}
            )
            fb["wikis"] += 1
            if w["default_listed"]:
                fb["default_listed"] += 1
            else:
                fb["suppressed"] += 1
            fb["good_pages"] += w["good_pages"]
            fb["total_pages"] += w["total_pages"]
            fb["files_count"] += w["files_count"]

    t1_endangered = sorted(
        [w for w in wikis.values() if w["tier"] == 1 and w["default_listed"] and not w["superseded_by"] and w["endangered_score"] >= 35],
        key=lambda x: -x["rescue_priority"],
    )[:25]
    summary["top_endangered_tier1"] = [
        {
            "wiki_id": w["wiki_id"], "name": w["canonical_name"], "farm": w["farm"],
            "good_pages": w["good_pages"], "endangered_score": w["endangered_score"],
            "endangered_level": w["endangered_level"], "rescue_priority": w["rescue_priority"],
            "risk_noise_score": w["risk_noise_score"],
            "reasons": json.loads(w["endangered_reasons"]),
        }
        for w in t1_endangered
    ]

    t3_top = sorted([w for w in wikis.values() if w["tier"] == 3 and w["default_listed"]], key=lambda x: -x["good_pages"])[:25]
    summary["top_tier3_projects"] = [
        {
            "wiki_id": w["wiki_id"], "name": w["canonical_name"], "kind": w["project_kind"],
            "license": w["license_spdx"], "good_pages": w["good_pages"],
            "risk_noise_score": w["risk_noise_score"],
            "snapshot_status": w["cultural_snapshot_status"], "readiness": w["integration_readiness"],
            "estimated_pd_year": w["estimated_pd_year"],
        }
        for w in t3_top
    ]

    (DATA_DIR / "catalog_summary.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
    print("\nSummary written to data/catalog_summary.json", flush=True)


if __name__ == "__main__":
    build_all()

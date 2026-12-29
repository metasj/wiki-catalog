# Dataset & Pipeline Changelog

All notable dataset builds, evaluator versions, schema changes, and importer upgrades for **`metasj/wiki-catalog`** are recorded here.

---

## `2026-12-29` — Dataset `v0.2.0` (`risk_noise_eval_v0.1.0` + `FORMAT.md` `db45034`)

### Risk + Noise First-Pass Cleanup (`risk_noise_eval_v0.1.0`)
- **Evaluator version run:** **`risk_noise_eval_v0.1.0`** (`scripts/risk_noise_eval.py`, suppress threshold **`>= 55`** out of `100`, runtime **`~8.8 s`** across all `116,026` wikis — deterministic, zero LLM/network cost).
- **Additive signal buckets (6 dimensions):**
  1. **Small / empty wikis:** `small:empty_wiki` (+30), `small:zero_good_pages` (+26), `small:micro_lt_10_pages` (+20), `small:tiny_lt_50_pages` (+10), `small:unpolled_farm_stub` (+14).
  2. **Stale wikis old enough to acquire spam:** `stale:eol_mw_<=1.27_spam_window` (+22), `stale:aging_mw_1.28..1.35_inactive` (+12), `stale:legacy_spam_prone_farm_*` (+15 for `editthis`, `wikkii`, `wiki-site`, `skywiki`).
  3. **Indicators of spam:** `spam:keyword_match` (+35), `spam:test_or_gibberish_slug` (+20), `spam:extreme_non_article_page_ratio` (+22 for `total/good > 25`), `spam:bot_account_farm_ratio` (+25), `spam:high_edits_near_zero_articles` (+18).
  4. **Few / zero editors:** `editors:zero_active` (+14), `editors:very_few_active` (+6), `editors:zero_admins_unmoderated` (+6).
  5. **Malware / domain-hijack / parking risk:** `malware_risk:defunct_or_parked_farm_*` (+28 for `skywiki`, `wiki-site`, `wikkii`), `malware_risk:http_*_hijack_or_dead` (+20 / +10), `malware_risk:raw_ip_host` (+25), `malware_risk:high_abuse_tld` (+22), `malware_risk:insecure_http_eol_mw` (+10).
  6. **Low-quality / duplicate / auto-generated content:** `quality:high_stub_ratio` (+15), `quality:under_5pct_content_pages` (+12), `quality:bot_dumped_low_edits_per_page` (+15), `quality:superseded_fork` (+18).
- **Default Search vs. Suppressed Longlist Split:**
  - **Default listed (`default_listed = 1`, indexed in `wikis_fts` via `wikis_default`):** **`100,473`** wikis (`84,764` Tier 1 · `214` Tier 2 · `15,495` Tier 3) — `44,142` `clean`, `37,675` `caution`, `18,656` `noisy`.
  - **Suppressed longlist (`default_listed = 0`, excluded from `wikis_fts` & default shard exports, zero outbound source URLs stored):** **`15,553`** wikis (`12,562` Tier 1 · `56` Tier 2 · `2,935` Tier 3) archived in `data/suppressed_longlist.jsonl.gz` (`0.23 MB`) strictly for completeness and deduplication.

### Schema & Export Changes
- Added `risk_noise_score`, `risk_noise_level`, `risk_noise_signals`, `risk_noise_eval_version`, and `default_listed` columns to `schema.sql`, plus `wikis_default` and `wikis_suppressed_longlist` views.
- Bound `wikis_fts` external content strictly to `wikis_default` so suppressed entries never appear in default FTS5 queries.
- Upgraded `scripts/export_naiad_sources.py` to emit latest Naiad `FORMAT.md` (`db45034`) `d/source/<wiki_id>.md` pages using Obsidian `> [!infobox]` callouts, clean global tags, and `copy: no` for Tier 3.

### Living Library Importer Upgrades (`scripts/import_to_naiad.py`)
- Adopted latest Naiad `FORMAT.md` (`db45034`): Obsidian `> [!infobox]` / `> [!navbox]` callouts (removed `:::infobox` and `nav:`), global `t:<Name>` tag pages and bare frontmatter tag names (removed `SUBWIKI/tag:` prefix), and `d:source/<slug>` manifests.
- Fixed MediaWiki list-vs-bold/italic regex ordering (eliminating `- Title**` / `- Goldrush***` lead-line corruption).
- Added `<gallery>` pre-converter with subwiki-scoped caption links, clean `{| ... |}` table cell wikilink/embed handling, duplicate `## References` deduplication, CJK leading-`:` cleanup, dangling `#REDIRECT` flagging (`quality: [broken-redirect]`), per-page spambot quarantine (`spam_pages_skipped`), DokuWiki `''monospaced''` / mixed `^...|` table / directive fixes, and Wikidot ACS blank-line collapse + `SCP-` ID normalization.

---

## `2026-12-29` — Dataset `v0.1.0` (Initial 3-Shard Build & Standalone Repo Split)
- Split out from `metasj/wiki-mcp` into standalone `metasj/wiki-catalog`.
- Built 3-shard SQLite catalog (`116,026` total wikis, `509,137` sources) from 27 WikiStats tables, WikiTeam 9-farm rosters, Indie Wiki Buddy, Markus-Rost MediaWiki list, Wikibase Cloud Discovery, Kiwix OPDS ZIMs, and curated projects (including `nccommons.org` and `openverse.org` as Tier 2 media wikis).
- Enforced strict Tier 2 NC-SA / NC policy (zero `-ND` entries; all `-ND` routed to Tier 3).
- Ran 45-wiki live engagement probe (`data/probe_sample.json`) and 141-wiki archive-first + polite live ShoutWiki `siteinfo` sweep (`data/shoutwiki_siteinfo_sweep.json`).

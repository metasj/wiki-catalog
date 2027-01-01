# Dataset & Pipeline Changelog

All notable dataset builds, evaluator versions, schema changes, and importer upgrades for **`metasj/wiki-catalog`** are recorded here.

---

## `2026-12-31` — Pipeline `v0.4.0` (Step A: 30 Wikis / 209k Pages, Multiprocessing, Per-Wiki Parquet & Hugging Face Hub)

### Step A Benchmark & Hugging Face Publication (`newpedia/modern-pedias`)
- Scaled archive-first ingestion to **30 diverse Tier 1 wikis** (`data/step_a_manifest.json`, `data/step_a_benchmark.json`) across **all 5 archive formats** (`mediawiki_xml`, `dokuwiki_ia`, `kiwix_zim`, `hf_parquet`, `git_markdown`) and **15+ languages/scripts**.
- **Totals (`naiad` `Light 0.1` `ccad675`):** **`208,930` live pages** (`6.18×` Pilot 2, `33.7×` Pilot 1), **`2,310,735` internal wikilinks**, **`330,543` global tag assignments**, **`0` `left_out`**, **`0` HTTP 404s**, **`0` HTTP errors**.
- **Published live to [`newpedia/modern-pedias`](https://huggingface.co/datasets/newpedia/modern-pedias) (120 files, companion to [`newpedia/vintage-pedias`](https://huggingface.co/datasets/newpedia/vintage-pedias)):**
  - **Canonical per-wiki Parquet (`zstd-6`, 30 files):** **`178.32 MB`** (`852 B/page`, `209,405` rows) — **`4.5×` smaller** than SQLite.
  - **Concordance Topic Index (`concordance/step_a_200k/`):** **`17.18 MB`** Parquet (`139,461` unique topics, `8,799` multi-wiki topics across 2–11 wikis, boilerplate & redirects filtered).
  - **Naiad `NPK2` Cold Packs (`cold-packs/step_a_200k/`, built via `metasj/naiad` `feat/cold-packs` `6539145`):** **`271.6 MB`** across `16` shards (`345,176` entries incl. all `d:concordance/*` records, `787 B/entry`, built in `22.4 s`). Verified live HTTP `Range` reads straight off HF Hub (`~104–115 KB` transferred per cold CLI lookup for `d:concordance/qemu`, `esolangs/Brainfuck`, and `d:concordance/amsterdam`).
  - **Subwiki Charters (`charters/step_a_200k/`):** `61` tiny `.md` files (30 `<slug>.md` charters with `kind: published`/`language:`, 30 `d/source/<slug>.md` manifests, and 1 `Modern_Pedias.md` `kind: view` charter) for Newpedia v.0 `hot.db`.
  - **Ready-to-serve Naiad SQLite `.db`:** **`801.49 MB`** (`3,836 B/page`; compressed `.db.zst` incl. 61 navigation pages: **`558.17 MB`**).
- **Live `naiad serve` latencies at 209k pages:** HTML p50 **`2.23 ms`**, `?raw` p50 **`0.98 ms`**, `?brief` p50 **`1.72 ms`** (verified skipping `> [!infobox]` callouts), `/s/search` FTS5 p50 **`16.86 ms`** (p95 `24.25 ms`).

### Pipeline Upgrades
- **Multiprocessing & resumable waves (`scripts/import_to_naiad.py`):** Added 4-core `ProcessPoolExecutor` conversion for both MediaWiki XML (`~3.5×` speedup on `frwikivoyage`) and Kiwix ZIM HTML, atomic per-wiki `<slug>.parquet` output, `--resume`, `--slice`, `--cleanup-staging`, and `--zst-db-out`.
- **Naiad `Light 0.1` (`ccad675`) compatibility:** Switched tag and source staging to exported folder paths (`t/<Name>.md`, `d/source/<slug>.md`), updated live benchmark endpoint to `/s/search`, and expanded localized `Category:`/`File:`/`#REDIRECT` prefixes for Icelandic, Swahili, Scottish Gaelic, Faroese, Maltese, Italian, and Polish.
- **New utilities:** Added [`scripts/parquet_to_naiad.py`](scripts/parquet_to_naiad.py) (materialize a Naiad SQLite `.db` directly from HF Parquet shards with optional `--subwikis` filter), [`scripts/publish_hf.py`](scripts/publish_hf.py) (Hugging Face Hub publisher + Dataset Card generator, with `--concordance-dir`, `--cold-packs-dir`, `--charters-dir`, and `--license` support), and [`scripts/build_concordance_pack.py`](scripts/build_concordance_pack.py) (builds `concordance_index.parquet` + `d:concordance/<folded_topic>` `NPK2` cold-pack streams).
- **Newpedia v.0 & Concordance Step B Coordination:** Added [`docs/NEWPEDIA_V0_CONCORDANCE_COORDINATION.md`](docs/NEWPEDIA_V0_CONCORDANCE_COORDINATION.md) aligning per-wiki Parquet + `NPK2` cold packs (`metasj/naiad` `feat/cold-packs`) + `mod_subwikis.go` (`all`) for on-the-fly multi-source view compilation with write-only-on-demand (`hot.db` Copy-on-Write + `derived_from:`), and added `language:` frontmatter to subwiki charters in `scripts/build_pilot_index.py`.

---

## `2026-12-29` — Pipeline `v0.3.0` (5×-Scale 10-Wiki Pilot, 30-Page Browser & Stress-Test Fixes)

### 5×-Scale Pilot Benchmark (`data/pilot_10_5x_manifest.json` & `data/pilot_10_5x_benchmark.json`)
- Selected 10 larger archived wikis across 5 archive formats (`mediawiki_xml`, `dokuwiki_ia`, `kiwix_zim`, `git_markdown`) and 6 languages/scripts (`kw`, `fr`, `en`, `zh`, `ru`, `pt`): `kwwiki`, `frwikivoyage`, `esolangs` (`CC0-1.0`), `postmarketos`, `lostmedia`, `zhpolandball`, `rtishchevo`, `openwrt-dw`, `ptwikivoyage-zim`, and `tldr-git` (`MIT`).
- Imported **33,815 pages** (`5.45×` Pilot 1's `6,199` pages; `152,536` wikilinks, `56,026` global tag assignments, `0` `left_out`, `0` HTTP 404s, `0` HTTP errors) into a fresh Naiad SQLite vault (`1.71 ms` HTML p50, `0.91 ms` `?raw` p50, `0.98 ms` `?brief` p50, `13.12 ms` FTS5 search p50).
- Added [`scripts/build_pilot_browser.py`](scripts/build_pilot_browser.py) to generate standalone interactive HTML pilot browsers (3 live-verified spotlight pages per source = 30 pages, 1× vs 5× scaling comparison, fenced code & Obsidian callout rendering, and `localStorage` review triage).

### Importer Stress-Test Fixes (`scripts/import_to_naiad.py`)
- **WikiTeam `zstd --long=31` support:** Set `zstd.ZstdDecompressor(max_window_size=1 << 31)` in `open_xml_stream` (resolved `Frame requires too much memory for decoding` on `zhpolandball`).
- **Kiwix ZIM dangling-redirect guard:** Added two-pass `valid_titles` verification in `import_kiwix_zim`, emitting `quality: [broken-redirect]` + `> [!note] Unresolved Redirect` for out-of-slice ZIM redirects (eliminated 404s on `ptwikivoyage-zim`).
- **Code block & plugin preservation:** Preserved MediaWiki `<syntaxhighlight>`/`<source>`/`<pre>` and DokuWiki `<code>`/`<file>` blocks as fenced Markdown code; harmonized French Wikivoyage travel listings (`{{Voir}}`, `{{Manger}}`, etc.) and `{{Info ...}}` infoboxes; converted DokuWiki `---- datatable/dataentry ----` plugin blocks to `> [!infobox]` callouts and stripped `<color>`/`<nowiki>`.
- **Multilingual & caption polish:** Added Cornish/French/Russian/Chinese/Portuguese/Polish `Category:`/`File:`/`#REDIRECT` aliases, stripped `DEFAULTSORT:`/`デフォルトソート:`, switched media captions to `_caption_` (eliminating list-regex collision on `kwwiki`), and upgraded `import_git_markdown` to global tags + optional `subdir` filtering.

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

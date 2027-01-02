# Dataset & Pipeline Changelog

All notable dataset builds, evaluator versions, schema changes, and importer upgrades for **`metasj/wiki-catalog`** are recorded here.

---

## `2027-01-02` — Pipeline `v0.7.0` (5-Pack Empirical Audit, Bare-Link/Clutter Economization, `run_wave.py` & Wave B5: 72 Wikis / 582k Pages / 1.005M `NPK2` Entries)

### 5-Pack Empirical Corpus Audit ([`scripts/analyze_corpus.py`](scripts/analyze_corpus.py), `data/corpus_audit_5packs.json`)
- Audited all `507,225` Parquet rows (`1,290.1 MB` raw / `354.2 MB` Zstd-6) across the first 5 packs:
  - **Pareto split:** `56.5%` of rows are `<1 KB` (`8.44%` of bytes; `19.6%` of all rows are redirects/broken redirects), while the top `10%` of articles hold `59.09%` of all bytes (`1%` hold `21.84%`, dominated by GFM tables `8.46%`, OpenWrt hardware bootlogs/dataentry `24.7 MB`, book chapters, and SE Q&A threads).
  - **Cross-subwiki duplication:** `0` exact cross-subwiki article duplicates (`0.00 MB`) and only `~57 KB` of shared `>=200 B` paragraphs across our 64 curated wikis.
  - **Top zero-loss byte savers:** Redundant YAML frontmatter (`80.80 MB` / `6.26%`, led by `source:` `31.52 MB` + `license:` `10.93 MB`) and redundant wikilink prefixes/pipe labels (`65.05 MB` / `5.04%` across `4.24M` links) exceed all classic apparatus sections combined (`References` + `See also` + `External links` + `Further reading` + `Gallery` + `Navigation` = `47.10 MB` / `3.90%` of body).
  - **Template transclusion ROI:** Repeated `>=10` occ / `>=120 B` blocks total `7.78 MB` net raw (`0.60%`) and only `0.30%` extra Zstd-6 compression (confirming selective semantic `![[d:template/...]]` for navboxes/banners + ingest-time clutter stripping beats hash-chunked prose).
  - **Multilingual consolidation:** Verified `metasj/naiad` `mod_subwikis.go` (`within()`, `subwikiPlaces()`, `subwikiLeads()` `parents()`) natively supports `<family>/<lang>/<Title>` (collapsing 22/64 current subwikis → 4 families, or 973 catalog wikis → 9 families, needing only a 1-line 3-letter code widening of `folderRe`).

### Economization Upgrades & Reusable Wave Orchestrator
- **Slim YAML frontmatter (`scripts/import_to_naiad.py`, `scripts/generate_charters.py`):** Enabled slim frontmatter by default (`--full-frontmatter` opt-out) — omits redundant per-page `source:` and `license:` when derivable from `d/source/<slug>` (`article:` URL template + `license:` per `FORMAT.md` line 115), keeps non-derivable `source:` URLs (Stack Exchange `questions/<id>/<slug>`, arbitrary HF dataset URLs), and reconstructs full `source_url` & `license` Parquet columns deterministically (`-3.3%` raw / `-1.1%` Zstd-6 on top of bare wikilinks).
- **Single-level `FAMILY-LANG` canonical slugs (`scripts/import_to_naiad.py`):** Extended `canonical_subwiki_slug()` to normalize multilingual family editions to single-level `<family>-<lang>` slugs (`wikipedia-es`, `wikivoyage-de`, `wikibooks-pl`, `wiktionary-yue`, `wikiversity-zh`, `vikidia-fr`, `archlinux-zh`) for clean lexical sorting while preserving unambiguous bare `[[Link]]` scoping.
- **Bare internal wikilinks (`scripts/import_to_naiad.py`):** Added `format_bare_wikilink()` emitting `[[Title]]` / `[[Title|Label]]` per Naiad `FORMAT.md` line 42 (saves `~5%` raw bytes on new waves; verified `115,541` bare links on `klexikon` and clean bare Hebrew links on `yeshiva`).
- **Leaked clutter stripping (`scripts/import_to_naiad.py`):** Stripped `.catlinks`, `#catlinks`, `.ambox`, `.mbox-text`, `.stub`, `.noprint`, `.mw-jump-link`, `.printfooter`, editor instruction hints, unexpanded `{{PAGENAME}}` sister links, and deduplicated Stack Exchange `1 answers 1` → `1 Answer` headings (`7,549` cleaned on `earthscience-se`).
- **Unified wave orchestrator ([`scripts/run_wave.py`](scripts/run_wave.py)) & 1B Review RFC ([`docs/RFC_BILLION_ARTICLE_REVIEW.md`](docs/RFC_BILLION_ARTICLE_REVIEW.md)):** Single-command wave pipeline plus a standalone Request for Independent Review covering the 0.58M baseline, 10× scaling plan (`6M–10M`), and 1B-article architecture & bottlenecks.

### Wave B5 — STEM, Engineering, Reference & Hebrew RTL (`data/step_b5_stem_global_manifest.json`, `data/step_b5_stem_global_benchmark.json`)
- Imported **8 Tier 1 wikis** (`en`, `de`, `es`, `he`): `gentoo` (`12,819` pages, `27.67 MB`), `klexikon` (`5,695`), `rationalwiki` (`18,626`, `36.46 MB`), `yeshiva` (`11,442`, Hebrew RTL — 25th language), `psiram` (`203`), `earthscience-se` (`9,150`), `eswikivoyage` (`5,541`), and `dewikivoyage` (`12,500`).
- **Totals:** **`75,984` pages** (`140.04 MB` Zstd-6 Parquet, `0` `left_out`, `0` HTTP 404s, HTML p50 `6.03 ms`, `?raw` p50 `1.12 ms`, FTS5 search p50 `15.19 ms`).
- **Concordance & `NPK2` Cold Packs (`step_b5_stem_global`):** `56,486` unique topics (`7.39 MB` Parquet, `1,421` multi-wiki topics) + `132,365` `NPK2` entries across 8 shards (`199.64 MB`, built in `23.68 s`).
- **Published to [`newpedia/modern-pedias`](https://huggingface.co/datasets/newpedia/modern-pedias):** Now hosts **6 packs · 72 wikis · `582,749` pages · `25` languages · `494.30 MB` Parquet · `746.68 MB` `NPK2` (`56` shards, `1,005,588` cold entries)**.

---

## `2027-01-02` — Pipeline `v0.6.0` (Canonical Format-Free Subwiki Slugs, Multi-Source Merging & Step B Waves B3–B4: 64 Wikis / 506k Pages)

### Canonical Format-Free Subwiki Slugs & Multi-Source Merging
- **Format-free subwiki identity (`scripts/import_to_naiad.py`, `scripts/build_concordance_pack.py`):** Added `canonical_subwiki_slug()` stripping archive-format suffixes (`-zim`, `-dw`, `-git`, `-xml`, `-ia`, `-hf`, `-parquet`, `-dokuwiki`, `-mediawiki`, `-kiwix`, `-dump`) so subwiki names reflect wiki identity rather than ingestion format. Added `_merge_parquet_rows()` to combine multiple archive sources sharing a `wiki_id` (preferring substantive, newer, richer pages) and `manual_review_conflicts.json` flagging when distinct `wiki_id`s collide on the same short slug. Added defensive format-suffix warnings in `scripts/build_concordance_pack.py`.
- **Retroactive canonicalization across existing 3 packs:** Canonicalized all 19 previously suffixed subwikis across `step_a_200k` (`openwrt`, `bashhackers`, `vikidia-es`, `ptwikivoyage`, `tldr`), `step_b1_ia` (`ubuntu-fr`, `zaanwiki`, `severance`), and `step_b2_kiwix` (`archlinux`, `proofwiki`, `consumerrights`, `vikidia-en/fr/it/eu`, `riichi`, `zdoom`, `scratch-fr`, `installgentoo`), rebuilt all 3 Concordance indexes, `NPK2` cold packs, and charters, synced to HF, and deleted all stale suffixed files.

### Wave B3 — Major Open Kiwix ZIMs & Stack Exchange Q&A (`data/step_b3_open_zims_manifest.json`, `data/step_b3_open_zims_benchmark.json`)
- **Kiwix Stack Exchange ZIM fix (`scripts/import_to_naiad.py`):** Fixed `import_kiwix_zim` so Pass 1 prioritizes substantive non-redirect HTML articles (and strictly filters `questions/` on `kiwix_zim_qa` Stack Exchange ZIMs instead of letting alphabetical `a/<id>` short-URL redirects consume `max_pages`), while Pass 2 emits only resolved redirects targeting imported articles; also preserved `<pre>` code blocks and `<blockquote>` blocks in `html_to_naiad_md`.
- Imported **8 Tier 1 Kiwix ZIMs** (`en`, `pt`, `ru`, `ca`): `citizendium` (`14,994` pages), `openstreetmap` (`14,998`), `dwarffortress` (`12,000`), `linguistics-se` (`10,000`, `16.22 MB` Parquet), `astronomy-se` (`9,998`, `14.44 MB` Parquet), `vikidia-pt` (`5,606`), `vikidia-ru` (`453`), and `vikidia-ca` (`784`).
- **Totals:** **`68,841` pages** (`57.72 MB` Zstd-6 Parquet, `0` `left_out`, `0` HTTP 404s, HTML p50 `3.45 ms`, `?raw` p50 `0.94 ms`, FTS5 search p50 `13.02 ms`).
- **Concordance & `NPK2` Cold Packs (`step_b3_open_zims`):** `59,339` unique topics (`7.06 MB` Parquet) + `127,514` `NPK2` entries across 8 shards (`85.46 MB`, `670 B/entry`, built in `11.37 s`).

### Wave B4 — Global IA MediaWikis, Wikimedia Incubator & Multilingual Wikivoyage (`data/step_b4_global_ia_manifest.json`, `data/step_b4_global_ia_benchmark.json`)
- Imported **7 Tier 1 global wikis** (`mul`, `de`, `es`, `nb`, `ru`, `ja`, `fr`): `incubatorwiki` (`20,498` pages across 255+ minority/endangered languages), `muenchenwiki` (`15,498`), `cordobapedia` (`14,999`), `lokalhistoriewiki` (`15,500`), `ruwikivoyage` (`8,721`), `jawikivoyage` (`3,131`), and `gwikifr` (`10,499`, recovered cleanly before XML truncation). (`wiki-wikiwebru` was replaced after its single IA datanode `dn904605` returned persistent HTTP 503.)
- **Totals:** **`88,853` pages** (`45.75 MB` Zstd-6 Parquet, `0` `left_out`, `0` HTTP 404s, HTML p50 `3.31 ms`, `?raw` p50 `0.95 ms`, FTS5 search p50 `7.74 ms`).
- **Concordance & `NPK2` Cold Packs (`step_b4_global_ia`):** `74,197` unique topics (`7.00 MB` Parquet) + `162,476` `NPK2` entries across 8 shards (`73.97 MB`, `455 B/entry`, built in `10.59 s`).

### 5-Pack Hugging Face Federation (`newpedia/modern-pedias`) & Tooling
- Added reusable [`scripts/generate_charters.py`](scripts/generate_charters.py) and [`scripts/update_hf_card.py`](scripts/update_hf_card.py) (plus `--skip-readme` in [`scripts/publish_hf.py`](scripts/publish_hf.py)) to publish unified multi-pack Dataset Cards exposing `all_tier1` plus all per-pack & `_concordance` configs.
- **Live 5-Pack HTTP `Range` Verification (`metasj/naiad#58` `cb055fd`):** Mounted all **5 packs (`48` shards, `873,223` entries, `547.04 MB` `NPK2`, `64` wikis, `506,765` pages across `24` languages)** directly from Hugging Face Hub: `GET /Amsterdam` compiled **18 canonical subwikis across all 5 packs** with `0` format suffixes, `GET /QEMU` compiled `5` subwikis, direct `?raw` cold reads succeeded across all 5 packs (including `astronomy-se`, `citizendium`, `ruwikivoyage`, `jawikivoyage`), and hot SQLite writes remained **`0`**.

---

## `2027-01-01` — Pipeline `v0.5.0` (Step B Waves B1 & B2: +19 Wikis / +140k Pages, Modular Multi-Pack `NPK2` & Truncated-XML Recovery)

### Wave B1 — IA-Archived MediaWikis & DokuWikis (`data/step_b1_ia_manifest.json`, `data/step_b1_ia_benchmark.json`)
- Imported **8 Tier 1 IA-archived wikis** (`3` DokuWikis + `5` multilingual/domain MediaWikis across `fr`, `nl`, `en`, `cs`, `de`): `ubuntu-fr-dw` (`5,897` pages), `zaanwiki-dw` (`4,954`), `severance-dw` (`355`), `wikiskripta` (`15,490`, Charles University Czech medical wiki recovered before mid-stream XML truncation), `fuerthwiki` (`15,407`), `wikibrest` (`7,002`), `wetzipedia` (`2,120`), and `coasterpedia` (`15,458`).
- **Totals:** **`66,683` rows** (`40.91 MB` Zstd-6 Parquet, `613 B/page`), **`0` `left_out`**, **`0` HTTP 404s**, **`0` HTTP errors** (live Naiad serve: HTML p50 `2.82 ms`, `?raw` p50 `0.78 ms`, `?brief` p50 `0.93 ms`, FTS5 search p50 `8.87 ms`).
- **Concordance & `NPK2` Cold Packs (`step_b1_ia`):** `46,525` unique topics (`5.43 MB` Parquet, `290` case-collisions resolved) + `112,906` `NPK2` entries across 8 shards (`61.9 MB`, `548 B/entry`, built in `4.46 s`).

### Wave B2 — Newly Discovered Kiwix ZIMs (`data/step_b2_kiwix_manifest.json`, `data/step_b2_kiwix_benchmark.json`)
- Imported **11 newly discovered Tier 1 Kiwix ZIMs** (`en`, `fr`, `it`, `eu`): `archlinux-zim` (ArchWiki, `12,000` pages), `proofwiki-zim` (ProofWiki, `15,000`), `consumerrights-zim` (`3,175`), `vikidia-en-zim` (`9,441`), `vikidia-fr-zim` (`15,000`), `vikidia-it-zim` (`10,000`), `vikidia-eu-zim` (`1,697`), `riichi-zim` (`1,318`), `zdoom-zim` (`4,584`), `scratch-fr-zim` (`675`), and `installgentoo-zim` (`561`).
- **Totals:** **`73,451` rows** (`31.57 MB` Zstd-6 Parquet, `430 B/page`), **`0` `left_out`**, **`0` HTTP 404s**, **`0` HTTP errors** (live Naiad serve: HTML p50 `3.61 ms`, `?raw` p50 `0.91 ms`, `?brief` p50 `1.13 ms`, FTS5 search p50 `6.55 ms`).
- **Concordance & `NPK2` Cold Packs (`step_b2_kiwix`):** `53,712` unique topics (`4.87 MB` Parquet, `1,130` multi-wiki topics, `2,012` case-collisions resolved) + `125,151` `NPK2` entries across 8 shards (`51.6 MB`, `413 B/entry`, built in `4.06 s`).

### Importer & Hugging Face Multi-Pack Upgrades
- **Importer resilience (`scripts/import_to_naiad.py`):** Added graceful `ET.ParseError` truncation recovery in `import_mediawiki_xml` (preserving all valid pages parsed before mid-stream WikiTeam EOF — immediately recovered `15,490` pages on `wikiskripta`), plus Czech (`#PŘESMĚRUJ`, `Soubor:`, `Obrázek:`, `náhled`), German (`Bild:`, `miniatur`, `hochkant`), and Dutch (`#DOORVERWIJZING`, `Categorie:`, `Bestand:`) prefixes.
- **Modular Multi-Pack Publication on [`newpedia/modern-pedias`](https://huggingface.co/datasets/newpedia/modern-pedias):** Now hosts **49 diverse Tier 1 wikis / `349,539` pages** across 3 independently mountable `NPK2` cold packs (`step_a_200k` + `step_b1_ia` + `step_b2_kiwix`), verified live over HTTP `Range` with [`metasj/naiad#58`](https://github.com/metasj/naiad/pull/58) (`cb055fd`) multi-pack Concordance merging.

---

## `2027-01-01` — Dataset `v0.3.0` (Global Multi-Language & Multi-Engine Discovery Expansion)

### 4-Wave Global Discovery Pipeline ([`scripts/discover_global_wikis.py`](scripts/discover_global_wikis.py))
- Added 4 auditable, compressed discovery feeds under `data/discovery/pass*.json.gz` (`380 KB` total) merged cleanly in `scripts/build_catalog.py` without ever downgrading verified licenses:
  - **Pass 1+2 (`pass12_wikidata_multilingual_kiwix.json.gz`, `1,942` unique entries — `+1,622` net new, `320` enriched):** API-verified Wikidata SPARQL (`Q171` wiki, `Q615699` online encyclopedia, `Q2166013` wiki farm, `Q33120876` Wikimedia projects, plus `P408` MediaWiki/DokuWiki/MoinMoin/PmWiki/TikiWiki/XWiki), multilingual Wikipedia lists (`de`, `ko`, `de:Regiowiki`), and `1,295` previously unmatched non-Wikimedia Kiwix OPDS ZIM archives (all `181` individual Stack Exchange sites, `17` Vikidia editions, `13` LibreTexts, `12` iFixit language editions, `243` DevDocs, `MDWiki`, `Psiram`, `Yeshiva`, `Scratch Wiki`, `OpenStreetMap Wiki`, `PhET`, `Gutenberg`, `freeCodeCamp`, `Open Textbook Library`).
  - **Pass 3 (`pass3_commoncrawl_engines.json.gz`, `2,555` unique entries — `+1,692` net new, `863` enriched):** Archive-backed multi-engine & non-English discovery via Internet Archive `collection:wikiteam` (`+461` DokuWikis, `+495` Japanese PukiWikis/WikiHouse, `+81` emerging farms, `+633` top independent MediaWikis, `+687` non-English independent wikis across 15 languages), Wikimedia Meta global Interwiki Map (`+138`), Wikidata non-MW engines (`+4`), Wikipedia encyclopedia lists (`+32`), Liquipedia esports roster (`46` Tier 1 CC BY-SA 3.0 wikis total), and polite concurrent `siteinfo` verification (`38/80` hosts verified live, `+14` promoted to Tier 1).
  - **Pass 4 (`pass4_github_wikis_gardens.json.gz`, `72` unique entries — `+72` net new):** Audited Markdown/CC-licensed GitHub content wikis, Quartz digital gardens, Obsidian vaults, and encyclopedias (`61` Tier 1 · `11` Tier 3; software apps and template repos strictly filtered out).
  - **Pass 5 (`pass5_eastasian_civic_expert_farms.json.gz`, `1,813` unique entries — `+1,775` net new, `38` enriched):** Wikimedia Incubator (`+255` active endangered/minority-language test wikis `>=5` pages, `CC-BY-SA-4.0`), LocalWiki API (`+1,500` civic city wikis, `CC-BY-4.0`), and a `58`-site curated global blind-spot cohort spanning scholarly/scientific (`IMSLP`, `CPDL`, `WikiPathways`, `Open Food Facts`, `Tatoeba`, `FactGrid`, `Pleiades`, `Lingua Libre`, `ProofWiki`, `OEIS`), medical (`WikiSkripta`, `Radiopaedia`, `DocCheck Flexikon`), East Asian (`HuijiWiki`, `OI Wiki`, `CTF Wiki`, `Libre Wiki`, `Qiuwen Baike`, `Moegirlpedia`, `WIKIWIKI.jp`, `atwiki.jp`, `seesaawiki.jp`, `Cosense`, `NicoNico Pedia`, `Pixiv Encyclopedia`, `BWIKI`, `MBA Lib`), European/Nordic/Arabic/Latin American/South Asian (`Klexikon`, `ZUM-Unterrichten`, `GenWiki`, `Movilab`, `Ubuntu-fr Doc`, `Enciclopedia Libre Universal`, `Znanie.Wiki`, `Store norske leksikon`, `Lex.dk`, `Marefa`, `EcuRed`, `TDV İslam Ansiklopedisi`, `Ekşi Sözlük`, `Austria-Forum`, `WikiAves`, `Konkani/Marathi Vishwakosh`, `Vikaspedia`, `Banglapedia`, `Webonary`).

### Expanded 3-Shard Totals & `risk_noise_eval_v0.1.0` Re-Run
- **Evaluator version run:** **`risk_noise_eval_v0.1.0`** (`7.23 s` across all `121,478` wikis). **`98.7%`** of the `+5,452` net new entries passed cleanly into default search (`+5,382` default listed vs. `+70` suppressed), with **`0`** strict tier-policy violations.
- **Total catalog:** **`121,478` unique wikis** (`+5,452` vs `v0.2.0`), **`467,580` linked sources** (`+13,808`).
  - **Tier 1 (Living Open Library):** **`100,117` total** (`87,511` default listed + `12,606` suppressed; `+2,791` wikis, crossing 100k Tier 1 entries).
  - **Tier 2 (NC / NC-SA Only, Zero `-ND`):** **`362` total** (`306` default listed + `56` suppressed; `+92` wikis, `+43%` default-listed expansion).
  - **Tier 3 (World Knowledge Catalog):** **`20,999` total** (`18,038` default listed + `2,961` suppressed; `+2,569` wikis, including audited `snl.no` / `lex.dk` `Mixed-CC-DB-Restricted` and `ecured.cu` `CC-BY-NC-ND-3.0`).
  - **Suppressed Longlist (URL-free deduplication):** **`15,623`** entries (`+70`).
- **Hugging Face Sync:** Updated `catalog/` snapshots (`tier1/2/3.jsonl.gz`, `suppressed_longlist.jsonl.gz`, `catalog_summary.json`) synced to [`newpedia/modern-pedias`](https://huggingface.co/datasets/newpedia/modern-pedias).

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

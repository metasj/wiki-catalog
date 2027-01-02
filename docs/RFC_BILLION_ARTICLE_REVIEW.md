# Request for Independent Review: Living Wiki Library, Naiad Cold Packs & Scaling to 1 Billion Articles

**Status:** Request for Technical & Architectural Review (v1, Jan 2027)  
**Repositories & Live Datasets:**
- Catalog & Importers: [`metasj/wiki-catalog`](https://github.com/metasj/wiki-catalog) (`v0.7.0`, `121,478` cataloged wikis / `467,580` sources)
- Wiki Engine & Cold-Pack Runtime: [`metasj/naiad`](https://github.com/metasj/naiad) (`FORMAT.md`, [`PR #58 feat/cold-concordance`](https://github.com/metasj/naiad/pull/58))
- Published Tier 1 Corpus: [`newpedia/modern-pedias`](https://huggingface.co/datasets/newpedia/modern-pedias) (`6` packs · `72` wikis · `582,749` pages · `1,005,588` cold entries)
- Companion Historical PD Corpus: [`newpedia/vintage-pedias`](https://huggingface.co/datasets/newpedia/vintage-pedias) (`CC0-1.0`)

---

## 1. Executive Summary & Purpose of This Review

We are building the **Living Wiki Library** and **Newpedia v.0**: an open, archive-first federation of public wikis and collaborative reference works compiled into a single navigable Markdown/SQLite/cold-pack architecture ([`naiad`](https://github.com/metasj/naiad)). Rather than running thousands of isolated MediaWiki/LAMP silos or scraping live sites, we ingest **existing public archives** (Wikimedia official XML dumps, Internet Archive WikiTeam `.zst`/`.7z`, DokuWiki `.7z`, Kiwix OpenZIM `.zim`, Hugging Face Parquet, and Git Markdown repositories) into canonical per-wiki Parquet shards and read-only, HTTP `Range`-mountable **Naiad `NPK2` cold packs**.

In Newpedia v.0, a tiny local SQLite database (`hot.db`) holds only subwiki charters and new/edited pages (**write-only-on-demand / Copy-on-Write**), while hundreds of thousands (and eventually billions) of read-only reference articles and cross-wiki **Concordance** indexes are served directly over HTTP `Range` from object storage (Hugging Face Hub Xet / S3 / R2 / local mirror).

We have proven the end-to-end pipeline at **~0.58 million articles (72 wikis, 25 languages, 1.005M `NPK2` entries)**. Before executing the **next 10× scale-up (`6M–10M` articles)** and locking in storage, naming, indexing, and search contracts that must survive to **1 billion articles**, we are seeking independent review of our architecture, bottlenecks, blind spots, and tradeoffs.

---

## 2. What Exists & Is Empirically Measured Today (~0.58M Baseline)

### 2.1 Catalog (`metasj/wiki-catalog`, Dataset `v0.3.0`)
- **`121,478` unique wikis** (`467,580` linked archive/live sources across `15+` wiki engines and `100+` languages), partitioned into 3 strict license shards:
  - **Tier 1 (Freedom Defined Open Licenses):** `100,117` wikis (`87,511` default-listed + `12,606` suppressed).
  - **Tier 2 (`CC BY-NC` / `CC BY-NC-SA` only; zero `-ND`):** `362` wikis (`306` listed + `56` suppressed, incl. `nccommons.org` and `openverse.org`).
  - **Tier 3 (World Knowledge / "Longest Now" Catalog):** `20,999` wikis (`-ND`, DB-restricted, proprietary, unknown; tracks cultural snapshots and public-domain horizons).
- **Deterministic Risk+Noise Triage (`risk_noise_eval_v0.1.0`):** Zero-LLM, `~7.2 s` across all `121,478` wikis; suppresses `15,623` empty/spam/defunct/malware-risk wikis into a URL-free deduplication longlist (`0` strict tier-policy violations).

### 2.2 Live Published Corpus (`newpedia/modern-pedias`, 6 Packs)

| Pack | Wikis | Pages | Parquet (`zstd-6`) | Unique Topics | Naiad `NPK2` Cold Pack |
| :--- | ---: | ---: | ---: | ---: | ---: |
| `step_a_200k` | `30` | `208,930` | `178.32 MB` | `139,461` | `273.98 MB` (`16` shards, `345,176` entries) |
| `step_b1_ia` | `8` | `66,679` | `40.91 MB` | `46,525` | `62.06 MB` (`8` shards, `112,906` entries) |
| `step_b2_kiwix` | `11` | `73,462` | `31.57 MB` | `53,712` | `51.58 MB` (`8` shards, `125,151` entries) |
| `step_b3_open_zims` | `8` | `68,841` | `57.72 MB` | `59,339` | `85.46 MB` (`8` shards, `127,514` entries) |
| `step_b4_global_ia` | `7` | `88,853` | `45.75 MB` | `74,197` | `73.97 MB` (`8` shards, `162,476` entries) |
| `step_b5_stem_global` | `8` | `75,984` | `140.04 MB` | `56,486` | `199.64 MB` (`8` shards, `132,365` entries) |
| **Total (6 packs)** | **`72`** | **`582,749`** | **`494.30 MB`** (`848 B/pg`) | — | **`746.68 MB`** (`56` shards, **`1,005,588`** entries) |

### 2.3 Live End-to-End Performance & Empirical Audit Findings (507k-Row Audit)
- **Zero-download HTTP `Range` serving (`metasj/naiad#58`):** Mounting 5 remote HF packs simultaneously (`48` shards / `873,223` entries) with a charter-only `hot.db` (`129` rows) compiled `GET /Amsterdam` across **18 subwikis spanning all 5 packs**, served warm direct `?raw` cold reads in **`1.0–1.3 ms`** (cold first-hit over WAN `~0.9–3.2 s`), and produced **`0` SQLite writes**.
- **Single-vault SQLite latency (209k pages):** HTML p50 `2.23 ms`, `?raw` p50 `0.98 ms`, `?brief` p50 `1.72 ms`, FTS5 search p50 `16.86 ms` (`801 MB` SQLite = `3.84 KB/page`, `4.5×` larger than Parquet).
- **Pareto size distribution:** `56.5%` of all rows are `<1 KB` (`8.44%` of raw bytes; `19.6%` of all rows are redirects/broken redirects), while the top `10%` of articles hold `59.1%` of bytes and the top `1%` hold `21.8%` (dominated by GFM tables `8.46%`, OpenWrt hardware bootlogs/`dataentry` `24.7 MB`, book chapters, and Q&A threads).
- **Cross-subwiki duplication:** `0` exact cross-subwiki article duplicates across the first 64 curated wikis (`~57 KB` shared `>=200 B` paragraphs total) — expected to rise sharply once Fandom/Miraheze/wiki.gg forks enter the corpus.
- **Zero-loss economizations just shipped (`v0.7.0`+):**
  1. **Bare internal wikilinks (`[[Title]]` / `[[Title|Label]]`)** using Naiad's native `subwikiLeads()` scoping — eliminates `65.05 MB` (`5.04%` raw / `~2.1%` Zstd-6).
  2. **Slim YAML frontmatter** inheriting default `source:` (`article:` URL template) and `license:` from `d/source/<slug>` (while preserving full `source_url` & `license` Parquet columns and non-derivable URLs like Stack Exchange `questions/<id>/<slug>`) — eliminates `42.45 MB` (`3.29%` raw / `~1.1%` Zstd-6).
  3. **Ingest-time clutter stripping** (`.catlinks`, `.ambox`, `.stub`, `{{PAGENAME}}` leftovers, editor hints, SE duplicate answer headings) rather than blind hash-transclusion of prose (which measured only `0.30%` extra Zstd-6 savings while adding an extra cold-pack `Range` lookup).

---

## 3. Current Architecture & Naming / Multilingual Model

```mermaid
flowchart LR
  A["Public Archives (XML/ZIM/7z/Git/Parquet)"] --> B["import_to_naiad.py (slim FM + bare links)"]
  B --> C["Per-Wiki Parquet (Zstd-6, 10k row groups)"]
  C --> D["build_concordance_pack.py"]
  D --> E["concordance_index.parquet + d:concordance/*"]
  D --> F["naiad cold build -> NPK2 Shards (128-pg Zstd blocks)"]
  E --> F
  F --> G["Object Storage / HF Hub Xet (HTTP Range)"]
  G --> H["Naiad / Newpedia v.0 (charter-only hot.db + CoW edits)"]
```

### 3.1 Single-Level Canonical Subwiki Naming (`FAMILY-LANG`)
- **Format-free identity:** Archive-format suffixes (`-zim`, `-dw`, `-git`, `-xml`, `-ia`, `-hf`) are stripped; multiple archives for the same `wiki_id` merge cleanly, and distinct-`wiki_id` collisions are flagged in `manual_review_conflicts.json`.
- **Single-level subwiki invariant (`FAMILY-LANG`):** Every subwiki stays strictly one level deep so bare internal links (`[[Hola]]`) resolve unambiguously inside `wikipedia-es/Hola` without nested-path ambiguity, while giving clean lexical grouping across editions:
  - `wikipedia-es`, `wikipedia-is`, `wikipedia-sw`, `wikipedia-sco`, ...
  - `wikivoyage-de`, `wikivoyage-es`, `wikivoyage-fr`, `wikivoyage-ja`, `wikivoyage-ru`, ...
  - `wikibooks-pl`, `wiktionary-yue`, `wikiversity-zh`, `vikidia-fr`, `archlinux-zh`, ...
  - Independent non-family wikis keep their canonical name (`openwrt`, `gentoo`, `muenchenwiki`, `lokalhistoriewiki`, `yeshiva`).

### 3.2 Planned Evolution for Parallel Translations (Phase 2)
Once parallel translation support lands in Naiad/Newpedia:
- A canonical multilingual family root (e.g., `/wikivoyage/Gdansk`) will hold the **parallel-translated corpus** and resolve to the reader's preferred language from user settings.
- An explicit trailing language code (`/wikivoyage/Gdansk/de`) will select the German version, falling back to a closely related language if unavailable, and offering to render a German version on the fly.
- Meanwhile, single-language sibling subwikis (`/wikivoyage-es/`, `/wikipedia-es/`) will hold **only uniquely distinct, non-parallel material** that diverges from or does not yet exist in the parallel corpus — cleanly separating shared multilingual knowledge from language-specific original writing.

---

## 4. Detailed Plan for the Next 10× Step (`0.58M → 6M–10M Articles`)

The immediate 10× milestone scales our live Hugging Face federation from **`582k` pages** to **`6M–10M` pages** (`~300–500` Tier 1 wikis).

### 4.1 Target 10× Corpus Mix (~8M Articles)
1. **Uncapped major independent & STEM wikis (~2.0M):** Lift our `10k–15k` Wave B caps on top Tier 1 wikis (`archlinux`, `gentoo`, `openstreetmap`, `citizendium`, `proofwiki`, `dwarffortress`, `mdwiki`, `appropedia`, `libretexts`, `rationalwiki`, `wikiskripta`, `lokalhistoriewiki`, `muenchenwiki`, top 30 Stack Exchange sites).
2. **Medium & regional Wikipedias + sister projects (~3.5M):** Uncapped dumps of 25–40 medium/minority Wikipedias (`wikipedia-eu/cy/eo/is/sw/sco/ast/gl/hr/et/lt/...`), all `29` Wikivoyages, top `20` Wikibooks/Wikisources/Wiktionaries, and full `incubatorwiki`.
3. **Rescued IA WikiTeam & DokuWiki archives (~1.5M):** Top 200 clean, Tier 1, high-endangerment independent MediaWikis & DokuWikis from `tier1.jsonl.gz` (prioritizing wikis already offline or on aging engines).
4. **Historical public-domain encyclopedias (~1.0M in `newpedia/vintage-pedias`):** 19th/early-20th-century encyclopedias (EncycNet TEI XML / Meyers / Brockhaus / EB11 / Diderot) mounted alongside modern packs for cross-century Concordance views.

### 4.2 Projected 10× Footprint (with Slim Frontmatter + Bare Links + Redirect Separation)
- **Raw Markdown:** `~18–22 GB` (down from ~`20–24 GB` prior to slim frontmatter + bare links).
- **Per-Wiki Zstd-6 Parquet:** **`~5.0–7.0 GB`** (`~650–750 B/page`).
- **`NPK2` Cold Packs:** **`~7.0–10.0 GB`** across `256`–`512` shards (`~8M` content pages + `~3M–4M` unique Concordance keys; removing `~19.6%` broken/inline redirect pages into compact per-subwiki redirect maps cuts cold index entries by `~2M`!).
- **Hot SQLite (`hot.db`):** `< 5 MB` (charters + `d/source/*` + user edits only).

### 4.3 Concrete Engineering Changes Needed *Before* 10×
1. **Decouple bulk ingestion from SQLite vault building (`--parquet-only`):** Right now `import_to_naiad.py` imports every wave into a local SQLite DB + runs a live benchmark (consuming ~20% of wall clock and `500 MB`–`1 GB` local disk per wave). For 10×, run bulk conversion strictly `Archive -> Parquet`, and run Naiad SQLite/cold-pack smoke benchmarks on a fixed validation subset.
2. **Global sharded Concordance pack (stop N-pack broadcast):** Mounting `6` packs (`56` shards) works well today, but mounting `60–100` wave packs causes `60–100` manifest reads on boot and `60–100` `d:concordance/<topic>` `Range` lookups per topic page! At 10×, build a **single global Concordance `NPK2` pack** (`64`–`128` shards, partitioned by `hash(folded_topic)`) merged across all Parquet files, while content pages live in domain/language-partitioned packs routed by a compact **`subwiki -> pack_url` directory** (`O(1)` lookup!).
3. **Separate redirect tables from content pages:** Store resolved redirects in a compact per-subwiki `d:redirects/<subwiki>` entry (or binary table) instead of `~1.6M` individual 150-byte Markdown pages, cutting cold-pack index size and FTS5 noise by `~17–20%`.
4. **Fork-clone deduplication (`blake2b` normalized body hash):** Flag/suppress verbatim cross-wiki copies before ingesting Fandom/Miraheze/wiki.gg/independent fork pairs.
5. **Parallel multi-machine or 32–64-core batch runner:** At our current `~150–400 pages/s/core` in Python (`mwparserfromhell` + `BeautifulSoup`), `8M` pages takes `~6–15 CPU-hours` (~15–30 minutes on a 32-core runner, vs. ~3 hours on our 4-core devbox).
6. **Consolidate the 18 existing non-`FAMILY-LANG` slugs** (`iswiki` → `wikipedia-is`, `dewikivoyage` → `wikivoyage-de`, `archlinuxcn` → `archlinux-zh`, etc.) cleanly during the 10× repack.

---

## 5. Scaling Trajectory to 1 Billion Articles (`0.58M → 10M → 100M → 1B`)

### 5.1 Where Does 1 Billion Articles Actually Come From?
A realistic, license-grounded inventory of 1B articles spans five layers:
1. **All Wikimedia projects (~180M–220M):** ~65M Wikipedia articles across 340+ languages, ~45M Wiktionary entries, ~15M Wikisource/Wikibooks/Wikiquote/Wikivoyage/Wikiversity pages, ~115M structured Wikidata item summaries (rendered as concise data/prose cards).
2. **Tier 1 independent & farm wikis (~150M–250M):** The long tail of `87,511` listed Tier 1 wikis (after `risk_noise_eval` spam filtering and fork-clone deduplication), plus major open technical/medical/scientific/civic wikis.
3. **Open Q&A, textbooks, code docs & reference corpora (~50M–100M):** 181 Stack Exchange sites, LibreTexts, OpenStax, DevDocs, RFCs, open scholarly lexicons/species/chemical databases.
4. **Historical public-domain encyclopedias & cultural snapshots (~20M–50M):** `vintage-pedias` + Tier 3 works entering the public domain over time ("Longest Now").
5. **Parallel translations & synthesized cross-lingual editions (~300M–400M+):** E.g., `10M–15M` core encyclopedic topics × `30` languages (either materialized in cold packs or rendered on demand and cached in an edge/object-store layer).

### 5.2 Empirical Scaling Table (Extrapolated from Measured `v0.7.0` Numbers)

| Metric | Today (`0.58M`) | Next 10× (`10M`) | 100× (`100M`) | Target (`1B`) |
| :--- | ---: | ---: | ---: | ---: |
| **Raw Markdown (slim FM + bare links)** | `1.29 GB` (pre-slim) | `~22 GB` | `~220 GB` | **`~2.2 TB`** |
| **Parquet (`zstd-6`, per-wiki / partitioned)** | `0.49 GB` | `~6.5 GB` | `~65 GB` | **`~650 GB`** |
| **`NPK2` Cold Packs (content + concordance)** | `0.75 GB` (`56` shards) | `~9 GB` (`256` shards) | `~90 GB` (`2,048` shards) | **`~0.9–1.0 TB`** (`16k–32k` shards) |
| **Concordance Topic Index (Parquet / NPK2)** | `~45 MB` | `~0.6 GB` | `~5 GB` | **`~40–60 GB`** |
| **Full-Text Search Index (if naive SQLite FTS5)** | `~1.3 GB` (across DBs) | `~12 GB` (borderline) | `~120 GB` (**breaks**) | **`~1.2 TB` (impossible single-file)** |
| **Ingest Compute (Python @ 250 pg/s/core)** | `~0.7 CPU-hr` | `~11 CPU-hr` | `~110 CPU-hr` | **`~1,100 CPU-hr`** (~`110 CPU-hr` in Go/Rust) |
| **Monthly Object Storage Cost (R2 / B2 / HF)** | Free (HF Hub) | Free (HF Hub) | Free–\$2/mo | **~\$15–\$25/mo** (raw storage; egress via CDN/R2) |

> [!IMPORTANT]
> **Key surprise:** At 1 billion articles, **raw blob storage is cheap and tractable (`~0.9–1.0 TB` `NPK2` + `~650 GB` Parquet)**. What breaks is **NOT storage size** — it is **lookup fan-out, full-text search, incremental updates, parser throughput, cross-language alignment, and spam/fork governance**.

---

## 6. Six Hard Engineering Bottlenecks Between 10M and 1B (Where We Want Critique)

1. **Routing & Lookup Fan-Out (`O(P)` Packs → `O(1)` Directory):**
   - Current `naiad -cold pack1,pack2,...` broadcasts `GetAll` across every mounted pack. That is great for `5–15` packs, acceptable to `30`, and completely breaks at `500+` packs.
   - **Proposed direction:** Two-level routing: (a) a tiny **`routing.json` / prefix table** mapping `<subwiki>` → exact pack base URL (`O(1)` for any `/w/<subwiki>/<Title>` read), and (b) a single **globally partitioned Concordance index** (`d:concordance/<hash_prefix>/<topic>` across `K` shards) so every `/Topic` compilation hits **1 shard** instead of `P` packs.
   - *Open tension:* How do independent third-party publishers federate their own packs into a Concordance without a single centralized rebuild? (Two-tier: core global Concordance + small list of `<= 10` overlay packs?)

2. **Full-Text Search at 100M–1B Articles:**
   - SQLite FTS5 shines up to `~5M–10M` pages (`~15 ms` p50 at 209k pages). At `100M–1B`, a single-file FTS5 table (`120 GB–1.2 TB`) is unviable.
   - **Candidate directions:**
     - **Option A (Static HTTP-`Range` Search Packs):** Sharded read-only inverted index (e.g., Tantivy / static Roaring-bitmap postings + BM25 blocks) served over HTTP `Range` from object storage (keeps Naiad's "zero-daemon / object-store-only" ethos, at higher tail latency).
     - **Option B (Two-Tier Search):** Keep fast in-process prefix/title + global tag + Concordance-topic search inside Naiad/cold-index (`~10–30 GB` for 1B titles/topics!), and delegate deep full-text/semantic search to an optional external sharded Tantivy/Meilisearch/Vespa sidecar.
     - **Option C (Language/Domain-Scoped Search Shards):** Only mount/index the FTS shards matching the user's active languages & views (`2–50M` docs instead of `1B`).

3. **Incremental Updates, Diffs & Cold-Pack Epochs:**
   - Rebuilding `1 TB` of `NPK2` every month when `wikipedia-en` updates `2%` of its pages is wasteful.
   - **Proposed direction:** LSM-style **cold epochs** (`base-2027Q1` + `delta-2027-02` + `delta-2027-03` + compact tombstone/redirect delta) compacted quarterly per-subwiki or per-shard-group, plus Wikimedia EventStreams / monthly dump diff ingestion.

4. **Parser Throughput & Markup Fidelity (Python → Go/Rust?):**
   - Our current Python pipeline (`mwparserfromhell` + `BeautifulSoup` + `libzim`) converts at `~150–400 pages/s/core` (`~1,100 CPU-hours` for 1B pages — doable in ~1 day on a 48-core cluster, but slow to re-run when `FORMAT.md` evolves).
   - Should we keep Python for long-tail exotic engines (DokuWiki, Wikidot, PukiWiki, TikiWiki) while writing a streaming **Go or Rust MediaWiki-XML + ZIM-HTML converter** (`5×–10×` faster, `~2,000–4,000 pages/s/core`, zero Python GIL/memory overhead) for the 85% of volume in MediaWiki + Kiwix?

5. **Cross-Language Alignment (`QID` vs. Title Folding) & Parallel Translations:**
   - String-folding `/Amsterdam` matches 18 subwikis by luck, but fails completely for `en/Germany` vs `de/Deutschland` vs `fr/Allemagne` vs `ja/ドイツ` vs `he/גרמניה`.
   - **Proposed direction:** Attach Wikidata `qid` (available directly from Wikimedia sitelinks + lightweight entity linking for non-WMF wikis) so Concordance keys support both **language-scoped titles** (`fr/mort`) and **concept QIDs** (`Q4`, `Q183`), feeding cleanly into `/Wikivoyage/Gdansk/de` parallel-translation resolution and related-language fallback (`pt ↔ es`, `nb ↔ da ↔ sv`, `ca ↔ es ↔ fr`, `uk ↔ ru`).
   - *Storage question:* At 30 parallel translations × 10M articles = 300M translated pages, should translations be **pre-materialized into cold packs** (`~250 GB` `NPK2`) or **rendered on the fly & cached in object storage** (only pre-materializing high-traffic top-10% articles)?

6. **Spam, Fork-Clone Explosion, License Mixing & Attribution at 100k Wikis:**
   - Our first 72 wikis were hand-curated (`0` exact cross-wiki duplicates). Scaling across `87,511` Tier 1 wikis (`47k` Fandom + `28k` Miraheze + `10k` independent) introduces massive spam farms, bot-generated stub wikis, and verbatim Fandom→independent forks.
   - How should we evolve `risk_noise_eval_v0.1.0` (e.g., adding **content-level** quality/spam sampling on the first 100 pages of a dump before full ingest, plus **MinHash/SimHash** fork-similarity clustering) AND enforce clean SPDX license compatibility (`CC-BY-SA-4.0` vs `3.0` vs `2.0` vs `GFDL-1.3` vs `CC0` vs `MIT`) when Newpedia compiles composite pages or accepts Copy-on-Write human edits?

---

## 7. Specific Questions for Independent Reviewers

We would especially value your critique on any of the following:

1. **Cold-Pack (`NPK2`) vs. Parquet-Direct Serving:** Is maintaining both Zstd-6 Parquet (for DuckDB/ML/HF Viewer) *and* `NPK2` (for low-latency HTTP `Range` serving in Naiad) worth the ~2× storage footprint at 1B scale (~`1.6 TB` combined), or could Naiad serve directly from indexed Parquet/Lance/Vortex or a unified format?
2. **Global Concordance Routing & Federation:** What is the cleanest way to avoid `O(P)` pack fan-out while still letting independent communities publish and mount their own third-party cold packs without central coordination?
3. **Search at 1B Articles:** Between static HTTP-`Range` search indexes, two-tier title/topic + external Tantivy/Meilisearch sidecar, and language-scoped local shards, which best fits a lightweight, self-hostable wiki engine like Naiad?
4. **Redirect & Stub Economics:** Nearly `20%` of wiki rows are redirects and `24%` are `<500 B` stubs. Should redirects move out of the page namespace into a dedicated per-subwiki redirect table, and should ultra-thin stubs be filtered or tiered differently?
5. **Single-Level `FAMILY-LANG` + Future Parallel Translations:** Do you see edge cases or migration traps in using `/wikipedia-es/Hola` today and later introducing `/wikipedia/Hola` (parallel) + `/wikipedia/Hola/de` (explicit lang with fallback) while keeping `/wikipedia-es/` for uniquely distinct Spanish content?
6. **LSM Cold Epochs & Freshness:** How would you structure monthly/streaming incremental updates across 1B cold articles (tombstones, renames, edit-war reverts, Concordance updates) without forcing full pack rebuilds?
7. **On-the-Fly vs. Pre-Materialized Parallel Translations:** What cache-hit / cost / latency crossover favors pre-building vs. lazy-rendering + caching 30-language parallel translations?
8. **Fork & Spam Defense Before Ingest:** What cheap, deterministic pre-ingest filters (dump-level sampling, SimHash/MinHash shingle overlap, link-graph topology) catch spam wikis and Fandom fork-clones before spending CPU-hours converting them?
9. **License Hygiene & Attribution (`slim frontmatter`):** Does inheriting default `license:` and `article:` URL templates from `d/source/<slug>` (while keeping full `license` & `source_url` Parquet columns and per-page `author`/`source_rev`/`source_date`) satisfy practical CC BY-SA / GFDL attribution expectations when pages are transcluded, quoted, or compiled into composite views?
10. **Biggest Blind Spot:** What failure mode, operational bottleneck, or socio-technical risk at `10M`, `100M`, or `1B` articles are we **not** seeing yet?

# Living Wiki Library → Concordance (Step B) & Newpedia v.0 Coordination Spec

> **Purpose:** Align the data formats, repository layout, and Naiad runtime seams across **`metasj/wiki-catalog`** (Living Wiki Library), **`metasj/naiad`** (`all` + `feat/cold-packs`), **`Concordance`** (Step B multi-org federation), and **Newpedia v.0** — so Newpedia can draw directly from existing wikis in the Living Library, **compile multi-source views on the fly**, and **only write new pages to live SQLite on demand**.

---

## 1. Two-Stage Distribution Strategy (Step A Personal → Step B Concordance Org)

| Stage | HF Destination | Scope | Artifacts | Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **Step A** *(staged, ready to push)* | `metasj/living-wiki-library` | 30 Tier 1 wikis (`208,930` pages, 5 archive formats, 15+ languages) | `data/tier1/step_a_200k/<subwiki>.parquet` (`178 MB`), `naiad-shards/step_a_200k.db.zst` (`558 MB`), `concordance/step_a_200k/` (`~19 MB`), `catalog/` | End-to-end validation of schema, charters, Concordance index, and Naiad cold-pack mounting |
| **Step B** *(federated)* | `Concordance/<dataset>` (HF org + GitHub org) | 2M–10M+ pages combining Living Wiki Library (`tier1`, optional `tier2` NC/NC-SA), `newpedia/vintage-pedias`, `omn/`, and external partner wikis | Per-wiki Parquet shards + merged **`NPK1` cold packs** (`cold-packs/<pack>/shard-XXXX.npk` + `manifest.json`) + unified **Concordance Index** (`concordance/<pack>/`) + tiny subwiki charter bundles (`charters/<pack>/`) | Shared backbone mounted read-only over HTTP Range requests by Newpedia v.0 and partner Naiad instances |

### Why Per-Wiki Parquet + `NPK1` Cold Packs (Not Monolithic SQLite)
- **Per-wiki Zstd-6 Parquet** (`~852 B/page`, `4.5×` smaller than SQLite) is the **canonical source of truth**: browsable in HF Dataset Viewer, queryable via DuckDB/`datasets`, deduplicated by HF Xet CDC, and lets any downstream consumer cherry-pick or rebuild a subset of subwikis (`scripts/parquet_to_naiad.py --subwikis ...`).
- **Sharded `NPK1` Cold Packs (`metasj/naiad` branch `feat/cold-packs`)** are the **zero-ETL runtime mount**: `naiad -db hot.db -cold https://huggingface.co/datasets/Concordance/.../resolve/main/cold-packs/<pack>/ serve` streams solid-block zstd entries over HTTP `Range` requests using only `~32 KB` RAM per 1M-entry shard. Independent contributors build packs in parallel and compose them via `naiad cold merge`.

---

## 2. How Newpedia v.0 Draws From the Living Library (4-Layer Architecture)

Newpedia v.0 should **never duplicate** existing Living Library wikis into its primary writable SQLite database. Instead, it separates **hot authored state** from **cold library packs**:

```
┌─────────────────────────────────────────────────────────────────────────┐
│ Reader / Agent requests GET /<Title>  or  GET /w/<View>/<Title>         │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ Layer 1: Hot Newpedia SQLite (hot.db) — WRITE ONLY ON DEMAND            │
│  • Native Newpedia pages & Copy-on-Write promoted pages (derived_from:) │
│  • Subwiki charters (<slug>.md with kind: published, title:, language:) │
│  • Provenance cards (d:source/<slug>) & Virtual Views (kind: view)      │
│  • Moderator deletions/tombstones, annotations, user accounts           │
│  ► If page exists in hot.db → serve immediately (Hot ALWAYS wins)       │
└───────────────────────────────────┬─────────────────────────────────────┘
                                    │ miss (no hot Newpedia page yet)
                                    ▼
┌─────────────────────────────────────────────────────────────────────────┐
│ Layer 2: Cold Concordance Index (d:concordance/<folded_topic> in NPK1)  │
│  • 1 HTTP Range lookup resolves every mounted subwiki covering <Title>  │
│  • Filters by View rules (draws:, language:, license: tier1, before:)   │
│  • Excludes wiki boilerplate (Main Page, FAQ, Sandbox, Contents)        │
└───────────────────────────────────┬─────────────────────────────────────┘
                 ┌──────────────────┼──────────────────┐
                 │ 1 source         │ 2+ sources       │ 0 sources
                 ▼                  ▼                  ▼
┌─────────────────────────┐ ┌─────────────────────────┐ ┌────────────────┐
│ Single Cold Source View │ │ On-the-Fly Composite    │ │ Missing Page   │
│ • Fetch 1 cold page via │ │   Concordance View      │ │ • Related      │
│   coldPool.Get(title)   │ │ • Ranked by salience,   │ │   concordance  │
│ • Attribution banner +  │ │   domain, date, license │ │   & search     │
│   license + [source]    │ │ • Dominant (4x): primary│ │ • Redlink to   │
│ • [Edit / Promote] ->   │ │   + other source lines  │ │   write new    │
│   CoW Rev 1 in hot.db   │ │ • Balanced: leads /     │ │   page on      │
│   with derived_from:    │ │   ![[subwiki/Title]]    │ │   demand       │
│                         │ │ • [Synthesize / Save] ->│ │                │
│                         │ │   writes hot.db ONLY on │ │                │
│                         │ │   explicit user/agent   │ │                │
│                         │ │   action                │ │                │
└─────────────────────────┘ └─────────────────────────┘ └────────────────┘
```

---

## 3. Exact Integration Seams in `metasj/naiad` (Already Built vs. 3 Small Bridges)

Inspecting `metasj/naiad` branches `all` (`a792da6`) and `feat/cold-packs` (`6332b87`) shows that **~85% of the machinery already exists**:

### Already Built in `metasj/naiad`
1. **`feat/cold-packs` (`mod_cold.go`):**
   - Sharded `NPK1` solid-block zstd+dictionary pack builder (`naiad cold build`), parallel pack merger (`naiad cold merge`), and HTTP `Range` reader (`httpRangeSource`).
   - **Hot SQLite always wins + Copy-on-Write (`Base: 0`, `ETag: "0"`):** reading a cold page emits `X-Naiad-Tier: cold`; opening `?edit` or `PUT`ting with `If-Match: "0"` materializes Revision 1 in `hot.db`.
   - **Blue links across 1B entries (`coldExist`):** resolves `[[subwiki/Title]]` existence without decompressing blocks.
2. **`all` (`mod_subwikis.go`, `mod_embed.go`, `mod_sources.go`, `mod_languages.go`):**
   - Subwiki charters (`kind: published`, `title:`, `language:`, `curators:`).
   - **Virtual views (`kind: view`, `draws: SubwikiA, SubwikiB`, `before: YEAR`)** that hold **zero pages of their own** and compile `/w/<View>/<Title>` on the fly (`showInView`).
   - **Topic overviews (`/<Title>`, `showTopic`)** using salience `max(0, log10(bytes) - 2)` and the `4×` dominance rule.
   - Live page transclusion (`![[subwiki/Title]]` via `mod_embed.go`) and clean source attribution bars (`mod_sources.go`).

### The 3 Small Bridges Needed to Connect `cold` + `subwikis` for Newpedia v.0
1. **Zero-New-Format Cold Concordance Key (`d:concordance/<folded_topic>`):**
   - Today, `mod_subwikis.go` (`s.topics`, `showTopic`, `showInView`) only queries SQLite's `topics`/`pages`/`revisions` tables, while `mod_cold.go` only handles exact-title lookups (`pool.Get(title)`).
   - **Bridge:** Store precomputed Concordance records under the valid `FORMAT.md` address `d:concordance/<folded_topic>` (and later `d:concordance/qid/<QID>`) **inside standard `NPK1` cold packs** (produced by `scripts/build_concordance_pack.py`).
   - `showTopic` and `showInView` fall back to `pool.Get("d:concordance/" + fold(bare))` — **1 HTTP Range request** returns every matching cold subwiki, its salience, language, license, date, and first-line brief with **zero new binary format** and **zero SQLite indexing of cold articles**.
2. **Multi-Pack Cold Mounts & View Filtering:**
   - Extend `-cold` to accept comma-separated pack URLs/dirs (or merge via `naiad cold merge`) and allow `kind: view` charters to specify optional filter keys:
     ```yaml
     ---
     kind: view
     title: Newpedia v.0 (Open Tier 1)
     draws: "*"
     licenses: [CC0-1.0, MIT, CC-BY-SA-3.0, CC-BY-SA-4.0, GFDL-1.3]
     languages: [en]
     ---
     ```
   - Ensure Tier 2 (`CC-BY-NC` / `CC-BY-NC-SA`) packs stay strictly isolated from Tier 1 (`CC-BY-SA`) views unless a view explicitly opts in.
3. **Copy-on-Write Synthesis Provenance (`derived_from`):**
   - When a user or agent promotes a single cold page or saves a synthesized composite page into `hot.db`, automatically pre-populate YAML frontmatter with:
     - `derived_from: [subwikiA/Title@rev, subwikiB/Title@rev]`
     - Computed compatible `license:` (e.g., `CC-BY-SA-4.0` when combining `CC0` + `CC-BY-SA-3.0/4.0`).
   - Keep `mod_embed.go` cold-aware (`coldPool.Get` fallback when rendering `![[subwiki/Title]]`) so a hot Newpedia page can transclude live sections from cold Living Library sources without copying their prose!

---

## 4. Empirical Step A Concordance Measurement (30 Wikis / 209k Pages)

Generated deterministically from the 30 Step A Parquet shards via [`scripts/build_concordance_pack.py`](../scripts/build_concordance_pack.py):

- **Input:** 30 per-wiki Parquet files (`178.32 MB`, `209,405` rows) — built in **`24.87 s`**
- **Filtered totals:** **`156,701` substantive articles** indexed (`44,338` redirects, `8,290` `t:`/`d:` meta pages, and `76` boilerplate pages excluded)
- **Topic convergence:** **`139,461` unique topics**, of which **`8,799` (`6.31%`)** are already covered by **2 to 11 distinct Step A wikis**:
  - **Multilingual / geographic convergence (up to 11 wikis per topic):** `Amsterdam`, `Oslo`, `Nepal`, `Costa Rica`, `Laos`, `Hong Kong`, `Bangladesh`, `Myanmar`, `Sydney` across `fowiki`, `frwikivoyage`, `gdwiki`, `iswiki`, `itwikivoyage`, `kwwiki`, `mtwiki`, `ptwikivoyage-zim`, `scowiki`, `swwiki`, `vikidia-es-zim`, `yuewiktionary`.
  - **Technical / software convergence (4–5 wikis per topic):**
    - `QEMU` (`69.4 KB` across `alpinelinux`, `archlinuxcn`, `nixos`, `osdev`, `postmarketos`)
    - `ZFS` (`83.7 KB` across `alpinelinux`, `archlinuxcn`, `nixos`, `osdev`)
    - `UEFI` (`75.8 KB` across `alpinelinux`, `archlinuxcn`, `nixos`, `osdev`)
    - `Python` (`41.9 KB` across `archlinuxcn`, `esolangs`, `nixos`, `osdev`, `postmarketos`)
    - `Git`, `Firefox`, `NetworkManager`, `GRUB` (4–5 wikis each)
  - **Boilerplate hygiene:** Automatically excludes wiki-meta titles (`Main Page` collided across 20/30 wikis; `FAQ` across 7; `Sandbox` across 5) so `/<Title>` never merges unrelated wiki homepages.
  - **Compact index footprint:** `concordance_index.parquet` is **`17.18 MB`** (`123 B/topic`; `concordance_npk.jsonl.gz` is **`16.38 MB`**) — scaling linearly to only **`~1.2 GB` at 10M unique topics** across Concordance Step B.

---

## 5. Standard Concordance Pack Contract (for External Contributors in Step B)

Any contributor adding a wiki pack to the `Concordance` organization needs only to publish:

1. **`data/<tier>/<pack>/<subwiki>.parquet`** — adhering to the Living Wiki Library Parquet schema (`wiki_id`, `subwiki`, `title`, `markdown`, `license`, `language`, `archetype`, `source_url`, `source_rev`, `source_date`, `tags`, `quality`, `bytes`).
2. **`charters/<pack>/`** — 1 `<subwiki>.md` charter (`kind: published`, `title:`, `language:`, `license:`, `source:`) + 1 `d/source/<subwiki>.md` provenance card per subwiki.
3. **`concordance/<pack>/concordance_index.parquet`** — built via `scripts/build_concordance_pack.py` (merged across Step B packs by `(folded_topic, qid)` in DuckDB/Python).
4. **`cold-packs/<pack>/shard-XXXX.npk` + `manifest.json`** — built via `naiad cold build` from `cold_pages.jsonl.gz` + `concordance_npk.jsonl.gz` and composable across packs via `naiad cold merge`.

---

## 6. Immediate Next Steps

1. **Publish Step A to `metasj/living-wiki-library`** (staged & ready; awaiting `HF_WRITE_TOKEN` or `repo.write` on `hf-wiki`), including `data/tier1/step_a_200k/`, `naiad-shards/step_a_200k.db.zst`, `concordance/step_a_200k/`, and `catalog/`.
2. **Stand up the `Concordance` org** on Hugging Face (and GitHub if desired) using the exact same repo layout (`scripts/publish_hf.py --repo-id Concordance/...`).
3. **Wire the 3-seam bridge in `metasj/naiad`** (merge `feat/cold-packs` with `all`, add `d:concordance/<folded_topic>` fallback in `mod_subwikis.go` + cold fallback in `mod_embed.go`, and `derived_from:` seeding on Copy-on-Write promotion).
4. **Test Newpedia v.0 end-to-end against Step A cold packs** (mount `step_a_200k` cold packs against an empty `newpedia_hot.db` containing only the 30 charters + 1 `kind: view` charter, and verify `/QEMU`, `/ZFS`, `/Amsterdam` compile on the fly with `0` SQLite writes until `?edit` is saved).

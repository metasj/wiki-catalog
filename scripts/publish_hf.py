#!/usr/bin/env python3
"""
Publish Living Wiki Library Step A (Parquet shards + optional prebuilt Naiad .db.zst
+ catalog metadata snapshots + Dataset Card) to Hugging Face Hub.

Uses $HF_TOKEN automatically via huggingface_hub (Xet content-defined chunking).
"""

import argparse
import json
import os
from pathlib import Path

from huggingface_hub import HfApi


def build_readme(
    bench: dict,
    repo_id: str,
    pack_name: str,
    zst_rel: str | None,
    concordance_stats: dict | None = None,
    cold_manifest: dict | None = None,
    has_charters: bool = False,
    license_id: str = "cc-by-sa-4.0",
) -> str:
    nb = bench["naiad_benchmark"]
    lat = nb["http_latency_ms"]
    pq = bench.get("parquet_export") or {}
    zst = bench.get("naiad_db_zst") or {}
    wikis = [w for w in bench["pilot_wikis"] if not w.get("error")]

    pq_mb = pq.get("total_bytes", 0) / 1e6
    db_mb = nb.get("db_bytes", 0) / 1e6
    zst_mb = zst.get("bytes", 0) / 1e6

    rows_md = []
    for w in wikis:
        pages_str = w.get("naiad_stdout", "").replace(" pages", "")
        rows_md.append(
            f"| `{w['slug']}` | {w['name']} | `{w['format']}` | `{w['license']}` | {pages_str} | {w.get('convert_s', 0):.1f}s | {w.get('naiad_import_s', 0):.1f}s |"
        )

    cold_metric_row = ""
    cold_layout_line = ""
    cold_quickstart = ""
    if cold_manifest:
        cold_mb = cold_manifest.get("total_pack_bytes", 0) / 1e6
        cold_entries = cold_manifest.get("total_entries", 0)
        cold_shards = cold_manifest.get("num_shards", 0)
        cold_metric_row = (
            f"\n| **Naiad `NPK1` Cold Packs** | **`{cold_mb:.2f} MB`** "
            f"(`{cold_shards}` shard(s), `{cold_entries:,}` entries incl. `d:concordance/*`, HTTP `Range`-mountable) |"
        )
        cold_layout_line = (
            f"\n- `cold-packs/{pack_name}/` — Sharded read-only Naiad `NPK1` cold packs (`shard-*.npk` + `manifest.json`) "
            f"mountable directly over HTTP `Range` requests with zero full download."
        )
        cold_quickstart = f"""
### Option B: Mount Directly Over HTTP `Range` in Naiad / Newpedia v.0 (`0` Local Copy)

```bash
# 1. Import only the tiny subwiki charters into a fresh hot SQLite DB (optional)
# 2. Serve all {cold_entries:,} entries & d:concordance/* straight from Hugging Face Hub over HTTP Range:
naiad -db newpedia_hot.db \\
  -cold https://huggingface.co/datasets/{repo_id}/resolve/main/cold-packs/{pack_name}/ \\
  serve

# Or inspect a single cold page or cross-wiki Concordance record without downloading the dataset:
naiad cold get -packs https://huggingface.co/datasets/{repo_id}/resolve/main/cold-packs/{pack_name}/ "d:concordance/qemu"
```
"""

    conc_metric_row = ""
    conc_layout_line = ""
    if concordance_stats:
        conc_mb = concordance_stats.get("concordance_parquet_bytes", 0) / 1e6
        conc_metric_row = (
            f"\n| **Concordance Topic Index** | **`{concordance_stats.get('unique_topics', 0):,}` topics** "
            f"(`{concordance_stats.get('multi_wiki_topics', 0):,}` multi-wiki, `{conc_mb:.2f} MB` Parquet) |"
        )
        conc_layout_line = (
            f"\n- `concordance/{pack_name}/concordance_index.parquet` — Cross-wiki topic concordance table "
            f"(`folded_topic`, `canonical_title`, `n_sources`, `languages`, `licenses`, `sources_json` with salience & brief)."
        )

    charters_layout_line = ""
    if has_charters:
        charters_layout_line = (
            f"\n- `charters/{pack_name}/` — Tiny subwiki charters (`<slug>.md` with `kind: published`, `title:`, `language:`) "
            f"and provenance cards (`d/source/<slug>.md`) for Newpedia v.0 `hot.db`."
        )

    zst_section = ""
    if zst_rel and zst:
        zst_section = f"""
### Option C: Instant Offline Ready-to-Serve Naiad SQLite Vault (`{zst_mb:.1f} MB` `.db.zst`)

```bash
hf download {repo_id} {zst_rel} --repo-type dataset --local-dir .
zstd -d {zst_rel} -o living_wiki.db
naiad -db living_wiki.db -addr 127.0.0.1:8080 -name "Living Wiki Library ({pack_name})" serve
```
"""

    lic_block = (
        f"license: {license_id}"
        if license_id != "other"
        else "license: other\nlicense_name: mixed-tier1-open-licenses\nlicense_link: https://freedomdefined.org/Definition"
    )

    pretty = (
        "Newpedia Modern Pedias — Living Wiki Library (Tier 1 Open Wikis)"
        if repo_id.startswith("newpedia/")
        else "Living Wiki Library (Tier 1 Open Wikis)"
    )

    return f"""---
{lic_block}
task_categories:
  - text-retrieval
  - question-answering
pretty_name: {pretty}
tags:
  - wiki
  - wikipedia
  - mediawiki
  - dokuwiki
  - kiwix
  - wikidot
  - markdown
  - naiad
  - newpedia
  - concordance
  - open-knowledge
configs:
  - config_name: {pack_name}
    data_files:
      - split: train
        path: data/tier1/{pack_name}/*.parquet
  - config_name: {pack_name}_concordance
    data_files:
      - split: train
        path: concordance/{pack_name}/concordance_index.parquet
---

# {pretty} (`{pack_name}`)

A clean, license-verified, Markdown-normalized snapshot of **{len(wikis)} diverse Tier 1 modern open wikis** (**{nb['pages']:,} pages**, **{nb['links']:,} internal wikilinks**, **{nb['tags']:,} global tag assignments**) converted strictly from **existing public archives** (Wikimedia official XML dumps, Internet Archive WikiTeam `.zst`/`.7z`, DokuWiki `.7z`, Kiwix OpenZIM `.zim`, Hugging Face Parquet, and Git Markdown repos) into [Naiad `FORMAT.md`](https://github.com/metasj/naiad/blob/main/FORMAT.md) Markdown.

Built and maintained by [`metasj/wiki-catalog`](https://github.com/metasj/wiki-catalog) for **Newpedia v.0** and the **Concordance** Living Wiki Library (companion to historical public-domain encyclopedias in [`newpedia/vintage-pedias`](https://huggingface.co/datasets/newpedia/vintage-pedias)).

## Summary Metrics

| Metric | Value |
| :--- | ---: |
| **Wikis Included** | `{len(wikis)}` (all 5 archive formats, Tier 1 free licenses only) |
| **Total Pages** | **`{nb['pages']:,}`** (`0` `left_out`, `{nb['http_404_count']}` HTTP 404s) |
| **Parquet Size (`zstd-6`, per-wiki files)** | **`{pq_mb:.2f} MB`** ({len(pq.get('shards', []))} file(s), `{pq.get('total_bytes', 0) / max(pq.get('total_rows', 1), 1):,.0f} B/page`) |{conc_metric_row}{cold_metric_row}
| **Naiad SQLite Vault (single-pass)** | **`{db_mb:.2f} MB`** (`{nb['bytes_per_page']:,.1f} B/page`; `.db.zst`: `{zst_mb:.2f} MB`) |
| **Live Naiad Read Latency (p50 / p95)** | HTML `{lat['page_html_p50']} / {lat['page_html_p95']} ms` · `?raw` `{lat['page_raw_p50']} / {lat['page_raw_p95']} ms` · `?brief` `{lat['page_brief_p50']} / {lat['page_brief_p95']} ms` |
| **Live Naiad FTS5 Search Latency** | `{lat['search_p50']} ms` p50 / `{lat['search_p95']} ms` p95 |

## Repository Layout

- `data/tier1/{pack_name}/<subwiki>.parquet` — Canonical per-wiki Zstd-6 Parquet files (10k row groups, browsable in HF Dataset Viewer & DuckDB; download one wiki or the whole split).{conc_layout_line}{cold_layout_line}{charters_layout_line}
- `naiad-shards/{pack_name}.db.zst` — Prebuilt ready-to-serve Naiad SQLite vault (`FORMAT.md` `ccad675`, FTS5 + link graph + global tags).
- `catalog/` — Full 116k-wiki `wiki-catalog` snapshots (`tier1.jsonl.gz`, `tier2.jsonl.gz`, `tier3.jsonl.gz`, URL-free `suppressed_longlist.jsonl.gz`, `catalog_summary.json`, `{pack_name}_manifest.json`, `{pack_name}_benchmark.json`).

## Parquet Schema

Each row represents one converted wiki page in Naiad `FORMAT.md` format:

- `wiki_id` (`string`): Canonical upstream host/ID (e.g., `esolangs.org`, `is.wikipedia.org`).
- `subwiki` (`string`): Short namespace prefix inside the unified vault (e.g., `esolangs`, `openwrt`).
- `title` (`string`): Full Naiad page title (`<subwiki>/<Title>` or `t:<Tag>`).
- `markdown` (`large_string`): Complete `FORMAT.md` document including YAML frontmatter (`source`, `license`, `author`, `source_rev`, `source_date`, `tags`, `quality`), Obsidian `> [!infobox]` callouts, fenced code blocks, GFM tables, and scoped `[[wikilinks]]`.
- `license` (`string`): Exact per-page SPDX license identifier (`CC0-1.0`, `MIT`, `CC-BY-SA-3.0`, `CC-BY-SA-4.0`, `GFDL-1.3`).
- `language` (`string`): ISO language code.
- `archetype` (`string`): Source ecosystem & archive format class.
- `source_url`, `source_rev`, `source_date` (`string`): Upstream provenance metadata.
- `tags`, `quality` (`list<string>`): Normalized global tag names & quality flags (`broken-redirect`, `stub`, etc.).
- `bytes` (`int32`): UTF-8 byte length of `markdown`.

## Quick Start

### Option A: Query Parquet directly with DuckDB / `datasets`

```python
from datasets import load_dataset
ds = load_dataset("{repo_id}", "{pack_name}", split="train", streaming=True)
print(next(iter(ds)))
```

Or materialize a local Naiad SQLite DB from any subset of subwikis:

```bash
python3 scripts/parquet_to_naiad.py \\
  --parquet-dir ./data/tier1/{pack_name} \\
  --naiad-bin /path/to/naiad \\
  --db-out ./living_wiki.db \\
  --subwikis esolangs,postmarketos,openwrt
```
{cold_quickstart}{zst_section}
## Included Wikis ({len(wikis)} Sources)

| Subwiki | Source | Format | License | Pages | Conv | `naiad import` |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: |
""" + "\n".join(rows_md) + """

## Licensing & Attribution

Every page preserves its exact per-page `source`, `license`, `author`, `source_rev`, and `source_date` in both the Parquet columns and the YAML frontmatter of `markdown`. All sources in `data/tier1/` carry [Freedom Defined](https://freedomdefined.org/Definition) open licenses (`CC0-1.0`, `MIT`, `CC-BY-SA-3.0`, `CC-BY-SA-4.0`, and `GFDL-1.3` for `archlinuxcn`). Downstream Newpedia views and Concordance compilations can filter strictly by SPDX license column.
"""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo-id", required=True, help="Target HF dataset repo ID, e.g. newpedia/modern-pedias")
    ap.add_argument("--pack-name", default="step_a_200k", help="Pack/config name under data/tier1/")
    ap.add_argument("--parquet-dir", required=True, help="Local directory of *.parquet files")
    ap.add_argument("--bench", required=True, help="Path to benchmark JSON report")
    ap.add_argument("--manifest", required=True, help="Path to manifest JSON")
    ap.add_argument("--zst-db", default="", help="Optional path to compressed .db.zst shard")
    ap.add_argument("--concordance-dir", default="", help="Optional local directory containing concordance_index.parquet & concordance_stats.json")
    ap.add_argument("--cold-packs-dir", default="", help="Optional local directory containing Naiad NPK1 shard-*.npk + manifest.json")
    ap.add_argument("--charters-dir", default="", help="Optional local directory containing subwiki charter .md files")
    ap.add_argument("--catalog-dir", default="data", help="Local wiki-catalog data/ directory for metadata snapshots")
    ap.add_argument("--license", default="cc-by-sa-4.0", help="HF Dataset Card license frontmatter value")
    ap.add_argument("--private", action="store_true", help="Create repo as private if new")
    ap.add_argument("--skip-readme", action="store_true", help="Skip overwriting README.md (use update_hf_card.py for multi-pack repos)")
    args = ap.parse_args()

    token = os.environ.get("HF_WRITE_TOKEN") or os.environ.get("HF_TOKEN")
    if not token:
        raise SystemExit("HF_WRITE_TOKEN or HF_TOKEN environment variable is required")

    api = HfApi(token=token)
    api.create_repo(repo_id=args.repo_id, repo_type="dataset", private=args.private, exist_ok=True)
    print(f"Ensured HF dataset repo: https://huggingface.co/datasets/{args.repo_id}", flush=True)

    bench = json.loads(Path(args.bench).read_text(encoding="utf-8"))
    zst_rel = f"naiad-shards/{args.pack_name}.db.zst" if args.zst_db and Path(args.zst_db).exists() else None

    conc_stats = None
    if args.concordance_dir and (Path(args.concordance_dir) / "concordance_stats.json").exists():
        conc_stats = json.loads((Path(args.concordance_dir) / "concordance_stats.json").read_text(encoding="utf-8"))

    cold_manifest = None
    if args.cold_packs_dir and (Path(args.cold_packs_dir) / "manifest.json").exists():
        cold_manifest = json.loads((Path(args.cold_packs_dir) / "manifest.json").read_text(encoding="utf-8"))

    has_charters = bool(args.charters_dir and Path(args.charters_dir).exists())

    # 1. Upload Dataset Card README.md
    if not args.skip_readme:
        readme_text = build_readme(
            bench,
            args.repo_id,
            args.pack_name,
            zst_rel,
            concordance_stats=conc_stats,
            cold_manifest=cold_manifest,
            has_charters=has_charters,
            license_id=args.license,
        )
        api.upload_file(
            path_or_fileobj=readme_text.encode("utf-8"),
            path_in_repo="README.md",
            repo_id=args.repo_id,
            repo_type="dataset",
            commit_message=f"Update dataset card for {args.pack_name}",
        )
        print("Uploaded README.md", flush=True)

    # 2. Upload per-wiki Parquet files
    api.upload_folder(
        folder_path=args.parquet_dir,
        path_in_repo=f"data/tier1/{args.pack_name}",
        repo_id=args.repo_id,
        repo_type="dataset",
        allow_patterns=["*.parquet"],
        commit_message=f"Upload {args.pack_name} per-wiki Zstd-6 Parquet files",
    )
    print(f"Uploaded Parquet shards -> data/tier1/{args.pack_name}/", flush=True)

    # 3. Upload prebuilt .db.zst shard if provided
    if zst_rel:
        api.upload_file(
            path_or_fileobj=args.zst_db,
            path_in_repo=zst_rel,
            repo_id=args.repo_id,
            repo_type="dataset",
            commit_message=f"Upload prebuilt Naiad SQLite shard {zst_rel}",
        )
        print(f"Uploaded {zst_rel}", flush=True)

    # 3b. Upload Concordance topic index (for Newpedia v.0 on-the-fly compilation)
    if args.concordance_dir and Path(args.concordance_dir).exists():
        cdir = Path(args.concordance_dir)
        for fname in ("concordance_index.parquet", "concordance_stats.json"):
            fp = cdir / fname
            if fp.exists():
                repo_p = f"concordance/{args.pack_name}/{fname}"
                api.upload_file(
                    path_or_fileobj=str(fp),
                    path_in_repo=repo_p,
                    repo_id=args.repo_id,
                    repo_type="dataset",
                    commit_message=f"Upload {repo_p}",
                )
                print(f"Uploaded {repo_p}", flush=True)

    # 3c. Upload Naiad NPK1 cold packs (HTTP Range mountable via `naiad -cold https://huggingface.co/...`)
    if args.cold_packs_dir and Path(args.cold_packs_dir).exists():
        api.upload_folder(
            folder_path=args.cold_packs_dir,
            path_in_repo=f"cold-packs/{args.pack_name}",
            repo_id=args.repo_id,
            repo_type="dataset",
            allow_patterns=["*.npk", "manifest.json"],
            commit_message=f"Upload {args.pack_name} Naiad NPK1 cold packs",
        )
        print(f"Uploaded cold packs -> cold-packs/{args.pack_name}/", flush=True)

    # 3d. Upload tiny subwiki charters & d/source manifests for Newpedia v.0 hot.db
    if has_charters:
        api.upload_folder(
            folder_path=args.charters_dir,
            path_in_repo=f"charters/{args.pack_name}",
            repo_id=args.repo_id,
            repo_type="dataset",
            allow_patterns=["*.md", "**/*.md"],
            commit_message=f"Upload {args.pack_name} subwiki charters and d/source manifests",
        )
        print(f"Uploaded charters -> charters/{args.pack_name}/", flush=True)

    # 4. Upload catalog metadata + manifest + benchmark JSONs
    cat_dir = Path(args.catalog_dir)
    meta_files = [
        (Path(args.manifest), f"catalog/{args.pack_name}_manifest.json"),
        (Path(args.bench), f"catalog/{args.pack_name}_benchmark.json"),
    ]
    for fname in ("tier1.jsonl.gz", "tier2.jsonl.gz", "tier3.jsonl.gz", "suppressed_longlist.jsonl.gz", "catalog_summary.json"):
        fp = cat_dir / fname
        if fp.exists():
            meta_files.append((fp, f"catalog/{fname}"))
    for local_p, repo_p in meta_files:
        api.upload_file(
            path_or_fileobj=str(local_p),
            path_in_repo=repo_p,
            repo_id=args.repo_id,
            repo_type="dataset",
            commit_message=f"Upload {repo_p}",
        )
        print(f"Uploaded {repo_p}", flush=True)

    print(f"\nDONE: https://huggingface.co/datasets/{args.repo_id}", flush=True)


if __name__ == "__main__":
    main()

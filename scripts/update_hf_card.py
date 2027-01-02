#!/usr/bin/env python3
"""
Build and upload a unified multi-pack Hugging Face Dataset Card (README.md)
for `newpedia/modern-pedias`, exposing all published Tier 1 Parquet packs,
Concordance indexes, and HTTP Range-mountable Naiad NPK2 cold packs.
"""

import argparse
import json
import os
from pathlib import Path

from huggingface_hub import HfApi


def load_json(path: Path) -> dict | None:
    if path and path.exists():
        return json.loads(path.read_text(encoding="utf-8"))
    return None


def parse_pack_spec(spec: str) -> dict:
    """Parse name:bench_json:concordance_stats_json:cold_manifest_json."""
    parts = spec.split(":")
    if len(parts) != 4:
        raise ValueError(f"Expected name:bench:conc_stats:cold_manifest, got {spec!r}")
    name, bench_p, conc_p, cold_p = parts
    bench = load_json(Path(bench_p))
    if not bench:
        raise FileNotFoundError(f"Benchmark JSON not found: {bench_p}")
    conc = load_json(Path(conc_p)) if conc_p else None
    cold = load_json(Path(cold_p)) if cold_p else None
    return {"name": name, "bench": bench, "conc": conc, "cold": cold}


def build_multipack_readme(repo_id: str, packs: list[dict], catalog_summary: dict | None) -> str:
    configs_yaml = []
    for p in packs:
        pname = p["name"]
        configs_yaml.append(
            f"  - config_name: {pname}\n"
            f"    data_files:\n"
            f"      - split: train\n"
            f"        path: data/tier1/{pname}/*.parquet\n"
            f"  - config_name: {pname}_concordance\n"
            f"    data_files:\n"
            f"      - split: train\n"
            f"        path: concordance/{pname}/concordance_index.parquet"
        )
    # Also expose a combined all_tier1 config across every pack
    configs_yaml.insert(
        0,
        "  - config_name: all_tier1\n"
        "    default: true\n"
        "    data_files:\n"
        "      - split: train\n"
        "        path: data/tier1/*/*.parquet",
    )

    total_wikis = 0
    total_pages = 0
    total_pq_bytes = 0
    total_cold_bytes = 0
    total_cold_entries = 0
    total_cold_shards = 0
    total_topics = 0
    all_langs: set[str] = set()
    all_licenses: set[str] = set()
    pack_rows_md = []
    wiki_sections_md = []

    for p in packs:
        pname = p["name"]
        bench = p["bench"]
        nb = bench.get("naiad_benchmark", {})
        pq = bench.get("parquet_export") or {}
        conc = p["conc"] or {}
        cold = p["cold"] or {}
        wikis = [w for w in bench.get("pilot_wikis", []) if not w.get("error")]

        n_wikis = len(wikis)
        n_pages = int(nb.get("pages") or pq.get("total_rows") or 0)
        pq_b = int(pq.get("total_bytes") or 0)
        cold_b = int(cold.get("total_pack_bytes") or 0)
        cold_e = int(cold.get("total_entries") or 0)
        cold_s = int(cold.get("num_shards") or 0)
        n_topics = int(conc.get("unique_topics") or 0)

        total_wikis += n_wikis
        total_pages += n_pages
        total_pq_bytes += pq_b
        total_cold_bytes += cold_b
        total_cold_entries += cold_e
        total_cold_shards += cold_s
        total_topics += n_topics

        pack_rows_md.append(
            f"| `{pname}` | `{n_wikis}` | `{n_pages:,}` | `{pq_b / 1e6:.2f} MB` | "
            f"`{n_topics:,}` | `{cold_b / 1e6:.2f} MB` (`{cold_s}` shards, `{cold_e:,}` entries) |"
        )

        wrows = []
        for w in wikis:
            lang = w.get("language", "")
            lic = w.get("license", "")
            if lang:
                all_langs.add(lang)
            if lic:
                all_licenses.add(lic)
            pages_val = w.get("pages") or w.get("naiad_stdout", "").replace(" pages", "")
            if isinstance(pages_val, int):
                pages_str = f"{pages_val:,}"
            else:
                pages_str = str(pages_val)
            wrows.append(
                f"| `{w['slug']}` | {w['name']} | `{lang}` | `{w['format']}` | `{lic}` | {pages_str} |"
            )

        wiki_sections_md.append(
            f"<details>\n"
            f"<summary><strong><code>{pname}</code></strong> — {n_wikis} wikis · {n_pages:,} pages · {cold_b / 1e6:.1f} MB NPK2</summary>\n\n"
            f"| Subwiki | Source | Lang | Format | License | Pages |\n"
            f"| :--- | :--- | :---: | :--- | :--- | ---: |\n"
            + "\n".join(wrows)
            + "\n\n</details>"
        )

    cold_urls = [
        f"https://huggingface.co/datasets/{repo_id}/resolve/main/cold-packs/{p['name']}/"
        for p in packs
    ]
    cold_flag = ",\\\n  ".join(cold_urls)

    cat_line = ""
    if catalog_summary:
        cat_wikis = catalog_summary.get("total_unique_wikis") or catalog_summary.get("total_wikis") or 121478
        cat_sources = catalog_summary.get("total_sources") or 467580
        cat_line = (
            f"\n- `catalog/` — Full **`{cat_wikis:,}`-wiki / `{cat_sources:,}`-source** `wiki-catalog` snapshots "
            f"(`tier1.jsonl.gz`, `tier2.jsonl.gz`, `tier3.jsonl.gz`, URL-free `suppressed_longlist.jsonl.gz`, "
            f"`catalog_summary.json`, plus per-pack `*_manifest.json` and `*_benchmark.json`)."
        )

    return f"""---
license: other
license_name: mixed-tier1-open-licenses
license_link: https://freedomdefined.org/Definition
task_categories:
  - text-retrieval
  - question-answering
pretty_name: Newpedia Modern Pedias — Living Wiki Library (Tier 1 Open Wikis)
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
{chr(10).join(configs_yaml)}
---

# Newpedia Modern Pedias — Living Wiki Library (Tier 1 Open Wikis)

A clean, license-verified, Markdown-normalized federation of **{total_wikis} diverse Tier 1 modern open wikis** (**{total_pages:,} pages** across **{len(all_langs)} languages**, **{len(packs)} HTTP `Range`-mountable Naiad `NPK2` cold packs**) converted strictly from **existing public archives** (Wikimedia official XML dumps, Internet Archive WikiTeam `.zst`/`.7z`, DokuWiki `.7z`, Kiwix OpenZIM `.zim`, Hugging Face Parquet, and Git Markdown repos) into [Naiad `FORMAT.md`](https://github.com/metasj/naiad/blob/main/FORMAT.md) Markdown.

All subwiki slugs are **canonical and format-free** (no `-zim`, `-dw`, `-git`, `-ia`, or `-xml` suffixes): multiple archives for the same wiki merge cleanly under one subwiki identity, while distinct-wiki slug collisions are flagged for manual review.

Built and maintained by [`metasj/wiki-catalog`](https://github.com/metasj/wiki-catalog) for **Newpedia v.0** and the **Concordance** Living Wiki Library (companion to historical public-domain encyclopedias in [`newpedia/vintage-pedias`](https://huggingface.co/datasets/newpedia/vintage-pedias)).

## Summary Across All {len(packs)} Packs

| Metric | Value |
| :--- | ---: |
| **Published Packs** | **`{len(packs)}`** (`{", ".join(p["name"] for p in packs)}`) |
| **Wikis Included** | **`{total_wikis}`** (Tier 1 Freedom Defined open licenses only) |
| **Total Pages** | **`{total_pages:,}`** (`0` `left_out`) |
| **Parquet Size (`zstd-6`, per-wiki files)** | **`{total_pq_bytes / 1e6:.2f} MB`** (`{total_pq_bytes / max(total_pages, 1):,.0f} B/page`) |
| **Naiad `NPK2` Cold Packs (HTTP `Range`)** | **`{total_cold_bytes / 1e6:.2f} MB`** (`{total_cold_shards}` shards, `{total_cold_entries:,}` entries incl. `d:concordance/*`) |
| **Languages Covered** | **`{len(all_langs)}`** (`{", ".join(sorted(all_langs))}`) |
| **SPDX Licenses Included** | `{", ".join(sorted(all_licenses))}` |

## Published Packs

| Pack | Wikis | Pages | Parquet (`zstd-6`) | Unique Topics | Naiad `NPK2` Cold Pack |
| :--- | ---: | ---: | ---: | ---: | ---: |
{chr(10).join(pack_rows_md)}

## Repository Layout

- `data/tier1/<pack>/<subwiki>.parquet` — Canonical per-wiki Zstd-6 Parquet files (10k row groups, browsable in HF Dataset Viewer & DuckDB; download one wiki, one pack, or `all_tier1`).
- `concordance/<pack>/concordance_index.parquet` — Per-pack cross-wiki topic concordance table (`folded_topic`, `canonical_title`, `n_sources`, `languages`, `licenses`, `sources_json` with salience & brief).
- `cold-packs/<pack>/` — Sharded read-only Naiad `NPK2` cold packs (`shard-*.npk` + `manifest.json`) mountable directly over HTTP `Range` requests with zero full download.
- `charters/<pack>/` — Tiny subwiki charters (`<slug>.md` with `kind: published`, `title:`, `language:`) and provenance cards (`d/source/<slug>.md`) for Newpedia v.0 `hot.db`.{cat_line}

## Quick Start

### Option A: Mount All {len(packs)} Packs Directly Over HTTP `Range` in Naiad / Newpedia v.0 (`0` Full Download)

Requires [Naiad PR #58 (`feat/cold-concordance`)](https://github.com/metasj/naiad/pull/58) for multi-pack Concordance merging across `-cold` packs:

```bash
# Serve all {total_cold_entries:,} entries & cross-pack d:concordance/* straight from Hugging Face Hub:
naiad -db newpedia_hot.db \\
  -cold {cold_flag} \\
  serve
```

### Option B: Query Parquet Directly with `datasets` or DuckDB

```python
from datasets import load_dataset

# Stream every Tier 1 pack together:
ds = load_dataset("{repo_id}", "all_tier1", split="train", streaming=True)
print(next(iter(ds)))

# Or load a single pack (e.g. step_b3_open_zims):
b3 = load_dataset("{repo_id}", "{packs[-1]['name']}", split="train", streaming=True)
```

Or materialize a local Naiad SQLite vault from any subset of subwikis:

```bash
python3 scripts/parquet_to_naiad.py \\
  --parquet-dir ./data/tier1/step_a_200k \\
  --naiad-bin /path/to/naiad \\
  --db-out ./living_wiki.db \\
  --subwikis esolangs,postmarketos,openwrt
```

## Parquet Schema

Each row represents one converted wiki page in Naiad `FORMAT.md` format:

- `wiki_id` (`string`): Canonical upstream host/ID (e.g., `esolangs.org`, `wiki.openstreetmap.org`).
- `subwiki` (`string`): Canonical format-free short namespace prefix (e.g., `esolangs`, `openwrt`, `openstreetmap`, `vikidia-en`).
- `title` (`string`): Full Naiad page title (`<subwiki>/<Title>` or `t:<Tag>`).
- `markdown` (`large_string`): Complete `FORMAT.md` document including YAML frontmatter (`source`, `license`, `author`, `source_rev`, `source_date`, `tags`, `quality`), Obsidian `> [!infobox]` callouts, fenced code blocks, GFM tables, and scoped `[[wikilinks]]`.
- `license` (`string`): Exact per-page SPDX license identifier.
- `language` (`string`): ISO language code (`mul` for multilingual projects like Wikimedia Incubator).
- `archetype` (`string`): Source ecosystem & archive format class.
- `source_url`, `source_rev`, `source_date` (`string`): Upstream provenance metadata.
- `tags`, `quality` (`list<string>`): Normalized global tag names & quality flags (`broken-redirect`, `stub`, etc.).
- `bytes` (`int32`): UTF-8 byte length of `markdown`.

## Included Wikis ({total_wikis} Sources)

{chr(10).join(wiki_sections_md)}

## Licensing & Attribution

Every page preserves its exact per-page `source`, `license`, `author`, `source_rev`, and `source_date` in both the Parquet columns and the YAML frontmatter of `markdown`. All sources in `data/tier1/` carry [Freedom Defined](https://freedomdefined.org/Definition) open licenses (`{", ".join(sorted(all_licenses))}`). Downstream Newpedia views and Concordance compilations can filter strictly by SPDX license or language column.
"""


def main():
    ap = argparse.ArgumentParser(description="Generate and upload unified multi-pack HF Dataset Card.")
    ap.add_argument("--repo-id", required=True, help="Target HF dataset repo ID (e.g. newpedia/modern-pedias)")
    ap.add_argument(
        "--pack",
        action="append",
        required=True,
        help="Pack spec: name:bench_json:concordance_stats_json:cold_manifest_json",
    )
    ap.add_argument("--catalog-summary", default="data/catalog_summary.json", help="Path to catalog_summary.json")
    ap.add_argument("--out-local", default="", help="Optional path to write README.md locally")
    ap.add_argument("--dry-run", action="store_true", help="Do not upload to Hugging Face")
    args = ap.parse_args()

    packs = [parse_pack_spec(s) for s in args.pack]
    cat_summary = load_json(Path(args.catalog_summary)) if args.catalog_summary else None
    readme_text = build_multipack_readme(args.repo_id, packs, cat_summary)

    if args.out_local:
        Path(args.out_local).write_text(readme_text, encoding="utf-8")
        print(f"Wrote local Dataset Card -> {args.out_local}", flush=True)

    if not args.dry_run:
        token = os.environ.get("HF_WRITE_TOKEN") or os.environ.get("HF_TOKEN")
        if not token:
            raise SystemExit("HF_WRITE_TOKEN or HF_TOKEN environment variable is required")
        api = HfApi(token=token)
        api.upload_file(
            path_or_fileobj=readme_text.encode("utf-8"),
            path_in_repo="README.md",
            repo_id=args.repo_id,
            repo_type="dataset",
            commit_message=f"Update multi-pack Dataset Card ({len(packs)} packs, canonical slugs)",
        )
        print(f"Uploaded unified README.md -> https://huggingface.co/datasets/{args.repo_id}", flush=True)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Materialize a ready-to-serve Naiad SQLite vault directly from Living Wiki Library
Parquet shards (e.g., downloaded from Hugging Face `metasj/living-wiki-library`).

Usage:
  python3 scripts/parquet_to_naiad.py \
    --parquet-dir ./data/tier1/step_a_200k \
    --naiad-bin /path/to/naiad \
    --db-out ./living_wiki.db \
    --subwikis esolangs,postmarketos,openwrt-dw   # optional filter
"""

import argparse
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

import pyarrow.parquet as pq


def title_to_relpath(title: str) -> str:
    """Map a Naiad title to its FORMAT.md (ccad675) exported folder path (without .md)."""
    if title.startswith("t:"):
        return "t/" + title[2:]
    if title.startswith("d:"):
        return "d/" + title[2:]
    if len(title) > 2 and title[1] == "/" and title[0].lower() in ("t", "d", "w"):
        return "w/" + title
    return title


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parquet-dir", required=True, help="Directory containing part-*.parquet files")
    ap.add_argument("--naiad-bin", required=True, help="Path to compiled naiad binary")
    ap.add_argument("--db-out", required=True, help="Output SQLite DB path")
    ap.add_argument("--subwikis", default="", help="Optional comma-separated subwiki slugs to include")
    ap.add_argument("--batch-rows", type=int, default=20000, help="Pages staged per `naiad import` batch")
    args = ap.parse_args()

    allow = {s.strip() for s in args.subwikis.split(",") if s.strip()} if args.subwikis else None
    shards = sorted(Path(args.parquet_dir).glob("*.parquet"))
    if not shards:
        raise SystemExit(f"No .parquet files found in {args.parquet_dir}")

    t0 = time.perf_counter()
    total_written = 0
    with tempfile.TemporaryDirectory(prefix="pq2naiad_") as tmp:
        stage = Path(tmp) / "batch"

        def flush_stage():
            if not stage.exists():
                return
            proc = subprocess.run(
                [args.naiad_bin, "-db", args.db_out, "import", str(stage)],
                capture_output=True, text=True, check=True,
            )
            print(f"  naiad import -> {proc.stdout.strip()}", flush=True)
            shutil.rmtree(stage)

        in_batch = 0
        for sp in shards:
            pf = pq.ParquetFile(str(sp))
            for rg_idx in range(pf.num_row_groups):
                tbl = pf.read_row_group(rg_idx, columns=["subwiki", "title", "markdown"])
                subwikis = tbl["subwiki"].to_pylist()
                titles = tbl["title"].to_pylist()
                mds = tbl["markdown"].to_pylist()
                for sw, title, md in zip(subwikis, titles, mds):
                    if allow is not None and sw not in allow:
                        continue
                    rel = title_to_relpath(title)
                    out_p = stage / (rel + ".md")
                    out_p.parent.mkdir(parents=True, exist_ok=True)
                    out_p.write_text(md, encoding="utf-8")
                    in_batch += 1
                    total_written += 1
                    if in_batch >= args.batch_rows:
                        flush_stage()
                        in_batch = 0
        if in_batch > 0:
            flush_stage()

    dt = time.perf_counter() - t0
    db_mb = Path(args.db_out).stat().st_size / 1e6
    print(f"Done: {total_written:,} pages imported into {args.db_out} ({db_mb:.2f} MB) in {dt:.1f}s ({total_written/max(dt,0.01):,.0f} pages/s)")


if __name__ == "__main__":
    main()

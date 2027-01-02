#!/usr/bin/env python3
"""
Unified single-command Wave Orchestrator for the Living Wiki Library:
  1. Archive-only import (`import_to_naiad.py`) -> per-wiki Zstd-6 Parquet + Naiad benchmark
  2. Cross-wiki Concordance index + cold-page JSONL (`build_concordance_pack.py`)
  3. Sharded Naiad NPK2 cold pack (`naiad cold build`) with clean pack name in manifest.json
  4. Canonical subwiki charters & d/source cards (`generate_charters.py`)
  5. Optional Hugging Face Hub publish (`publish_hf.py --skip-readme`)

Eliminates ad-hoc per-wave bash glue across Step B waves (B5, B6, ...).
"""

import argparse
import json
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd: list[str], cwd: Path) -> None:
    print(f"\n$ {' '.join(cmd)}", flush=True)
    subprocess.run(cmd, cwd=str(cwd), check=True)


def main():
    ap = argparse.ArgumentParser(description="Run a complete Living Wiki Library Step B wave.")
    ap.add_argument("--pack-name", required=True, help="Pack identifier, e.g. step_b5_stem_open")
    ap.add_argument("--manifest", required=True, help="Path to wave manifest JSON")
    ap.add_argument("--bench-out", required=True, help="Path to benchmark JSON output")
    ap.add_argument("--work-dir", required=True, help="Local scratch working directory for this wave")
    ap.add_argument("--naiad-bin", required=True, help="Path to compiled Naiad binary (with `cold build`)")
    ap.add_argument("--workers", type=int, default=4, help="Parallel converter workers")
    ap.add_argument("--shards", type=int, default=8, help="NPK2 shard count")
    ap.add_argument("--repo-id", default="", help="Optional HF dataset repo ID (e.g. newpedia/modern-pedias) to publish to")
    ap.add_argument("--skip-import", action="store_true", help="Skip import_to_naiad.py (build packs from existing parquet/)")
    ap.add_argument("--no-resume", action="store_true", help="Do not pass --resume to import_to_naiad.py")
    args = ap.parse_args()

    repo_root = Path(__file__).resolve().parent.parent
    work = Path(args.work_dir)
    pq_dir = work / "parquet"
    conc_dir = work / "concordance"
    cold_dir = work / "cold_packs"
    charters_dir = work / "charters"

    # 1. Import wikis -> per-wiki Parquet + live Naiad benchmark
    if not args.skip_import:
        cmd = [
            sys.executable, "scripts/import_to_naiad.py",
            "--manifest", args.manifest,
            "--naiad-bin", args.naiad_bin,
            "--work-dir", str(work),
            "--parquet-dir", str(pq_dir),
            "--workers", str(args.workers),
            "--cleanup-staging",
            "--report-out", args.bench_out,
        ]
        if not args.no_resume:
            cmd.append("--resume")
        run(cmd, repo_root)

    # 2. Build Concordance index + cold_pages.jsonl.gz
    run([
        sys.executable, "scripts/build_concordance_pack.py",
        "--parquet-dir", str(pq_dir),
        "--out-dir", str(conc_dir),
        "--emit-cold-pages",
    ], repo_root)

    # 3. Build sharded Naiad NPK2 cold packs (concatenate gzip streams cleanly)
    combined = conc_dir / "combined_cold.jsonl.gz"
    with combined.open("wb") as out_fh:
        for part in (conc_dir / "cold_pages.jsonl.gz", conc_dir / "concordance_npk.jsonl.gz"):
            with part.open("rb") as in_fh:
                shutil.copyfileobj(in_fh, out_fh)

    if cold_dir.exists():
        shutil.rmtree(cold_dir)
    cold_dir.mkdir(parents=True, exist_ok=True)
    try:
        run([
            args.naiad_bin, "cold", "build",
            "-in", str(combined),
            "-out", str(cold_dir),
            "-shards", str(args.shards),
            "-block", "128",
            "-level", "better",
        ], repo_root)
    finally:
        combined.unlink(missing_ok=True)

    # Ensure manifest.json records the real pack name instead of directory basename ("cold_packs")
    mf_path = cold_dir / "manifest.json"
    if mf_path.exists():
        mf = json.loads(mf_path.read_text(encoding="utf-8"))
        mf["name"] = args.pack_name
        mf_path.write_text(json.dumps(mf, indent=2) + "\n", encoding="utf-8")

    # 4. Generate canonical subwiki charters + d/source cards
    if charters_dir.exists():
        shutil.rmtree(charters_dir)
    run([
        sys.executable, "scripts/generate_charters.py",
        "--manifest", args.manifest,
        "--bench", args.bench_out,
        "--out-dir", str(charters_dir),
    ], repo_root)

    # 5. Optional Hugging Face Hub publish (preserving unified multi-pack Dataset Card)
    if args.repo_id:
        run([
            sys.executable, "scripts/publish_hf.py",
            "--repo-id", args.repo_id,
            "--pack-name", args.pack_name,
            "--parquet-dir", str(pq_dir),
            "--bench", args.bench_out,
            "--manifest", args.manifest,
            "--concordance-dir", str(conc_dir),
            "--cold-packs-dir", str(cold_dir),
            "--charters-dir", str(charters_dir),
            "--skip-readme",
        ], repo_root)

    print(f"\nWave {args.pack_name} complete!", flush=True)


if __name__ == "__main__":
    main()

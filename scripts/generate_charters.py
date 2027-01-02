#!/usr/bin/env python3
"""
Generate Naiad subwiki charters (`<slug>.md` with `kind: published`) and
provenance cards (`d/source/<slug>.md`) from a wave manifest + benchmark JSON.
"""

import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser(description="Generate Naiad subwiki charters and d/source cards.")
    ap.add_argument("--manifest", required=True, help="Wave manifest JSON")
    ap.add_argument("--bench", required=True, help="Wave benchmark JSON")
    ap.add_argument("--out-dir", required=True, help="Output charters directory")
    args = ap.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    bench = json.loads(Path(args.bench).read_text(encoding="utf-8"))
    by_slug = {w["slug"]: w for w in bench.get("pilot_wikis", []) if not w.get("error")}

    out = Path(args.out_dir)
    src_dir = out / "d" / "source"
    src_dir.mkdir(parents=True, exist_ok=True)

    count = 0
    for entry in manifest:
        slug = entry["slug"]
        bw = by_slug.get(slug)
        if not bw:
            continue
        name = entry["name"]
        lang = entry.get("language", "en")
        lic = entry.get("license", "")
        fmt = entry.get("format", "")
        base_url = entry.get("base_url", "")
        archive_url = entry.get("url", "")
        wiki_id = entry.get("wiki_id", slug)
        pages_str = bw.get("naiad_stdout", "").replace(" pages", "").strip()
        try:
            pages_fmt = f"{int(pages_str):,}"
        except ValueError:
            pages_fmt = pages_str or str(bw.get("parquet_rows", 0))

        charter = (
            f"---\n"
            f"kind: published\n"
            f"title: {name}\n"
            f"language: {lang}\n"
            f"license: {lic}\n"
            f"source: {base_url}\n"
            f"tags: [subwiki, {fmt}, lang-{lang}]\n"
            f"---\n"
            f"# {name}\n\n"
            f"Published Tier 1 archive of [{name}]({base_url}) (`{lic}`, `{fmt}`, {pages_fmt} pages).\n"
        )
        (out / f"{slug}.md").write_text(charter, encoding="utf-8")

        if fmt == "mediawiki_xml":
            article_tmpl = f"{base_url.rstrip('/')}/wiki/{{}}"
        elif entry.get("archetype") == "kiwix_zim_qa" or fmt == "hf_parquet":
            article_tmpl = ""
        else:
            article_tmpl = f"{base_url.rstrip('/')}/{{}}"
        article_line = f"article: {article_tmpl}\n" if article_tmpl else ""

        source_card = (
            f"---\n"
            f"title: {name}\n"
            f"source: {base_url}\n"
            f"{article_line}"
            f"license: {lic}\n"
            f"language: {lang}\n"
            f"tags: [source, tier-1, {fmt}]\n"
            f"---\n"
            f"# {name}\n\n"
            f"> [!infobox] {name}\n"
            f"> subwiki: {slug}\n"
            f"> wiki_id: {wiki_id}\n"
            f"> format: {fmt}\n"
            f"> license: {lic}\n"
            f"> language: {lang}\n"
            f"> archive_url: {archive_url}\n"
            f"> pages: {pages_fmt}\n"
        )
        (src_dir / f"{slug}.md").write_text(source_card, encoding="utf-8")
        count += 1

    print(f"Generated {count} subwiki charters + d/source cards -> {out}", flush=True)


if __name__ == "__main__":
    main()

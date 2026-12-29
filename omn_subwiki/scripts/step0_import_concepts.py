#!/usr/bin/env python3
"""Step 0: Fetch all existing concepts/ articles from https://naiad.newpedia.net/
and save raw copies plus omn/ superset pages."""

import json
import os
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

BASE_URL = "https://naiad.newpedia.net/w/"
ROOT = Path("/home/antigravity/metasj/wiki-catalog/omn_subwiki")
RAW_DIR = ROOT / "raw" / "naiad_base"
VAULT_OMN = ROOT / "vault" / "omn"


def fetch_raw(page: str) -> str:
    url = BASE_URL + urllib.parse.quote(page, safe="/") + "?raw"
    req = urllib.request.Request(
        url,
        headers={"User-Agent": "naiad-omn-builder/0.1 (research subwiki builder; polite rate limit)"},
    )
    with urllib.request.urlopen(req, timeout=20) as resp:
        return resp.read().decode("utf-8")


def parse_frontmatter(md: str):
    if md.startswith("---\n"):
        end = md.find("\n---\n", 4)
        if end != -1:
            return md[4:end], md[end + 5 :]
    return "", md


def main():
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    VAULT_OMN.mkdir(parents=True, exist_ok=True)

    # Fetch base overview pages
    for page in ["index", "contents", "List of NLP research areas", "synthesis", "contradictions"]:
        txt = fetch_raw(page)
        safe = page.replace(" ", "_").replace("/", "__")
        (RAW_DIR / f"{safe}.md").write_text(txt, encoding="utf-8")
        time.sleep(0.15)

    contents = (RAW_DIR / "contents.md").read_text(encoding="utf-8")
    # Extract all [[concepts/...]] links in order
    slugs = []
    seen = set()
    for m in re.finditer(r"\[\[concepts/([^\]|]+)", contents):
        slug = m.group(1).strip()
        if slug not in seen:
            seen.add(slug)
            slugs.append(slug)

    print(f"Found {len(slugs)} concepts/ pages on naiad.newpedia.net")

    manifest = []
    (RAW_DIR / "concepts").mkdir(parents=True, exist_ok=True)

    for i, slug in enumerate(slugs, 1):
        page_name = f"concepts/{slug}"
        txt = fetch_raw(page_name)
        (RAW_DIR / "concepts" / f"{slug}.md").write_text(txt, encoding="utf-8")

        fm, body = parse_frontmatter(txt)
        title_m = re.search(r"^#\s+(.+)$", body, re.M)
        title = title_m.group(1).strip() if title_m else slug.replace("-", " ").title()
        def_m = re.search(r"## Definition\s*\n+([^\n]+)", body)
        summary = def_m.group(1).strip() if def_m else ""

        # Convert internal [[concepts/foo...]] links to [[omn/foo...]] inside omn/
        # while keeping [[sources/...]], [[List of NLP research areas]], etc. intact
        omn_body = re.sub(r"\[\[concepts/", "[[omn/", body)

        # Update frontmatter to add derived_from and origin
        fm_lines = [line for line in fm.splitlines() if line.strip()]
        fm_lines.append(f"derived_from: concepts/{slug}")
        fm_lines.append("origin: base-concepts")
        omn_md = "---\n" + "\n".join(fm_lines) + "\n---\n" + omn_body.lstrip("\n")
        if not omn_md.endswith("\n"):
            omn_md += "\n"

        (VAULT_OMN / f"{slug}.md").write_text(omn_md, encoding="utf-8")
        manifest.append(
            {
                "slug": slug,
                "title": title,
                "summary": summary,
                "source_page": page_name,
                "source_url": f"https://naiad.newpedia.net/w/concepts/{slug}",
                "origin": "base-concepts",
            }
        )
        if i % 10 == 0 or i == len(slugs):
            print(f"  fetched {i}/{len(slugs)}: {slug} ({title})")
        time.sleep(0.12)

    (ROOT / "raw" / "base_concepts_manifest.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print("Saved base_concepts_manifest.json")


if __name__ == "__main__":
    main()

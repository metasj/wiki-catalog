#!/usr/bin/env python3
"""
Multi-format Living Wiki Importer & Stress-Test Harness for Naiad.

Imports ALREADY-ARCHIVED wiki dumps (never hitting live wiki sites) into a fresh
real `naiad` SQLite instance, converting heterogeneous wiki formats into Naiad
FORMAT.md-compliant Markdown with per-stage timing, cleanliness diagnostics, and
live Naiad HTTP/SQLite benchmarking.

Supported archive formats:
  - mediawiki_xml : .xml / .xml.bz2 / .xml.gz / .xml.zst / .xml.7z / wikidump.7z
  - dokuwiki_ia   : Save The Web dokuwiki-dumper .7z / .tar.gz / .zip
  - kiwix_zim     : OpenZIM .zim (pre-rendered HTML via libzim)
  - hf_parquet    : Hugging Face Parquet datasets (e.g. Wikidot SCP, Fandom)
  - git_markdown  : Cloned Git Markdown/wiki repos (*.wiki.git, nlab, etc.)
"""

import argparse
import bz2
import gzip
import html as html_mod
import io
import json
import os
import re
import shutil
import sqlite3
import subprocess
import sys
import tarfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
import zipfile
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import mwparserfromhell
import pyarrow as pa
import pyarrow.parquet as pq
import zstandard as zstd
from bs4 import BeautifulSoup

UA = "LivingWikiLibraryImporter/0.1 (https://github.com/metasj/wiki-catalog; archive-only)"

MAINT_CAT_RE = re.compile(
    r"(stub|cleanup|articles?\s+(with|needing|lacking|that)|pages?\s+(with|using)|"
    r"cs1|all\s+disambiguation|hidden\s+categor|wikipedia|short\s+description|"
    r"use\s+(dmy|mdy|american|british)|unsourced|citation|orphaned|unreferenced|"
    r"candidates?\s+for\s+deletion|redirects?\s+from)",
    re.I,
)

INVALID_TITLE_CHARS = re.compile(r"[\[\]|#<>\x00-\x1f]")


def safe_naiad_title(subwiki: str, raw_title: str) -> str | None:
    """Map an upstream page title to a valid Naiad FORMAT.md path `<subwiki>/<Title>`."""
    t = raw_title.strip().replace("_", " ")
    t = re.sub(r"\s+", " ", t)
    t = INVALID_TITLE_CHARS.sub("-", t)
    # Prevent path traversal or empty segments
    t = t.replace("\\", "-").strip("/")
    parts = [p.strip() for p in t.split("/") if p.strip() and p.strip() not in (".", "..")]
    if not parts:
        return None
    full = f"{subwiki}/" + "/".join(parts)
    if len(full.encode("utf-8")) > 240:
        # Truncate cleanly on UTF-8 boundary
        b = full.encode("utf-8")[:235]
        full = b.decode("utf-8", errors="ignore").rstrip("/ ")
    return full


def format_bare_wikilink(
    subwiki: str, raw_target: str, label: str | None = None, escape_pipe: bool = False
) -> str | None:
    """Format a same-subwiki wikilink using Naiad FORMAT.md bare syntax `[[Title]]` / `[[Title|Label]]`.
    Naiad's `mod_subwikis.go` (`subwikiLeads`) resolves bare links inside `<subwiki>/<Page>` natively,
    saving ~5% raw corpus bytes over redundant `[[<subwiki>/Title|Title]]`."""
    nt = safe_naiad_title(subwiki, raw_target)
    if not nt:
        return None
    prefix = f"{subwiki}/"
    bare = nt[len(prefix):] if nt.startswith(prefix) else nt
    lbl = (label or "").strip()
    if not lbl or lbl == bare:
        return f"[[{bare}]]"
    sep = "\\|" if escape_pipe else "|"
    return f"[[{bare}{sep}{lbl}]]"


def _default_article_template(spec: dict) -> str:
    """Return Naiad FORMAT.md `article:` URL template for d/source/<slug> (empty if non-derivable)."""
    base = (spec.get("base_url") or "").rstrip("/")
    if not base:
        return ""
    fmt = spec.get("format", "")
    arch = spec.get("archetype", "")
    if arch == "kiwix_zim_qa" or fmt == "hf_parquet":
        # Stack Exchange URLs contain numeric question IDs; HF datasets have arbitrary URLs.
        return ""
    if fmt == "mediawiki_xml":
        return f"{base}/wiki/{{}}"
    return f"{base}/{{}}"


def _derive_source_url(spec: dict, full_title: str) -> str:
    """Deterministically reconstruct upstream source URL from d/source/<slug> `article:` template."""
    tmpl = _default_article_template(spec)
    if not tmpl or "/" not in full_title or full_title.startswith(("t:", "d:")):
        return ""
    bare = full_title.split("/", 1)[1]
    if spec.get("format") == "mediawiki_xml":
        return tmpl.replace("{}", urllib.parse.quote(bare.replace(" ", "_"), safe="/:"))
    return tmpl.replace("{}", urllib.parse.quote(bare, safe="/:"))


def _render_slim_fm(lines: list[str]) -> str:
    """Render YAML frontmatter block only if at least one per-page override field is present."""
    if not lines:
        return ""
    return "---\n" + "\n".join(lines) + "\n---\n"


def download_file(url: str, dest: Path) -> tuple[float, int]:
    t0 = time.perf_counter()
    if dest.exists() and dest.stat().st_size > 0:
        return 0.0, dest.stat().st_size
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp = dest.with_suffix(dest.suffix + ".part")
    headers = {"User-Agent": UA}
    hf_tok = os.environ.get("HF_TOKEN")
    if hf_tok and "huggingface.co" in url:
        headers["Authorization"] = f"Bearer {hf_tok}"
    last_err = None
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=180) as r, open(tmp, "wb") as f:
                shutil.copyfileobj(r, f, length=1 << 18)
            tmp.rename(dest)
            return time.perf_counter() - t0, dest.stat().st_size
        except Exception as e:
            last_err = e
            if attempt < 2:
                time.sleep(2 * (attempt + 1))
    raise last_err


SPAM_PAGE_TITLE_RE = re.compile(
    r"(?:bitcoin|casino|poker|slot88|viagra|cialis|payday\s*loan|buy\s*cheap|"
    r"essay\s*writing|network\s*marketing|fire\s*insurance\s+\d+|poster\s+for\s+health\s+\d+)",
    re.I,
)
SPAM_PAGE_BODY_RE = re.compile(
    r"(?:network\s+marketing\s+internet\s+business|dollar\s+general\s+reports|"
    r"payday\s+loan|online\s+casino|buy\s+viagra|bitcoin_and_the_anachronism)",
    re.I,
)
IP_AUTHOR_RE = re.compile(r"^\d{1,3}(?:\.\d{1,3}){3}$")


def is_spam_page(title: str, author: str, raw_text: str) -> bool:
    """Fast, cheap heuristic to quarantine legacy spambot pages (e.g. 2012-2014 EditThis spam)."""
    if SPAM_PAGE_TITLE_RE.search(title):
        return True
    if SPAM_PAGE_BODY_RE.search(raw_text[:2000]):
        return True
    # Classic spambot fingerprint: IP author + title ending in space + 1-3 digit counter + noisy short-tweet soup
    if IP_AUTHOR_RE.match(author or "") and re.search(r"\s\d{1,3}$", title.strip()):
        if raw_text.count("<<") >= 1 or raw_text.count("RT ") >= 1 or "http://" in raw_text[:1000]:
            return True
    return False


def _clean_tag_name(raw_cat: str) -> str:
    """Normalize a category name into a clean global Naiad FORMAT.md tag name (no colons, no subwiki prefix)."""
    t = raw_cat.strip().replace(" ", "_")
    t = re.sub(r"[:\[\]|#<>\x00-\x1f/]+", "_", t).strip("_.")
    return t[:80]


def _format_callout_box(kind: str, heading: str, kv_rows: list[tuple[str, str]]) -> str:
    """Format an Obsidian-style callout box per latest Naiad FORMAT.md (db45034)."""
    lines = [f"> [!{kind}] {heading.strip() or kind.capitalize()}"]
    for k, v in kv_rows:
        clean_v = re.sub(r"\s+", " ", v).strip()[:240]
        if clean_v:
            lines.append(f"> {k}: {clean_v}")
    return "\n".join(lines)


def convert_mw_table(block: str, subwiki: str) -> str:
    """Best-effort MediaWiki `{| ... |}` table to GFM Markdown table with clean links/embeds."""
    rows = []
    cur_row = []
    for line in block.splitlines():
        s = line.strip()
        if s.startswith("{|") or s.startswith("|+"):
            continue
        if s.startswith("|}"):
            if cur_row:
                rows.append(cur_row)
            break
        if s.startswith("|-"):
            if cur_row:
                rows.append(cur_row)
                cur_row = []
            continue
        if s.startswith("!") or s.startswith("|"):
            sep = "!!" if s.startswith("!") else "||"
            body = s[1:]
            for cell in body.split(sep):
                # Strip cell HTML/style attributes like `style="..." | value` without breaking [[a|b]]
                m_attr = re.match(r"^\s*(?:(?:class|style|colspan|rowspan|align|valign|width|bgcolor|scope)\s*=\s*(?:\"[^\"]*\"|'[^']*'|[^\s|]+)\s*)+\|\s*(.*)$", cell, re.I)
                if m_attr:
                    cell = m_attr.group(1)
                # Strip unexpanded templates like {{coord|...}} inside table cells
                cell = re.sub(r"\{\{[^{}]*\}\}", "", cell)
                # Convert File/Image links inside cells cleanly before escaping remaining pipes
                cell = re.sub(
                    r"\[\[(?:File|Image|Datei|Fichier|Archivo|Ficheiro|Imagem|Biliþ|Restren|Файл|Изображение|文件|圖像|图像|Plik):([^\]|]+)(?:\|[^\]]*)?\]\]",
                    lambda m: f"![[{m.group(1).strip().replace(' ', '_')}]]",
                    cell,
                    flags=re.I,
                )
                # Convert internal wikilinks inside cells cleanly to bare Naiad wikilinks
                def _cell_wl(m):
                    tgt = m.group(1).strip().split("#", 1)[0]
                    lbl = (m.group(2) or tgt).strip()
                    return format_bare_wikilink(subwiki, tgt, lbl, escape_pipe=True) or lbl
                cell = re.sub(r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]", _cell_wl, cell)
                cell = re.sub(r"<[^>]+>", " ", cell)
                cell = re.sub(r"\s+", " ", cell).strip()
                # Escape stray unescaped pipes (keeping our `\|` inside wikilinks)
                cell = re.sub(r"(?<!\\)\|", "/", cell)
                cur_row.append(cell)
    if not rows:
        return ""
    ncols = max(len(r) for r in rows)
    if ncols == 0 or ncols > 25:
        return ""
    out = []
    header = (rows[0] + [""] * ncols)[:ncols]
    out.append("| " + " | ".join(header) + " |")
    out.append("| " + " | ".join(["---"] * ncols) + " |")
    for r in rows[1:]:
        padded = (r + [""] * ncols)[:ncols]
        out.append("| " + " | ".join(padded) + " |")
    return "\n".join(out)


def convert_wikitext_to_naiad(
    subwiki: str,
    title: str,
    wikitext: str,
    meta: dict,
    stats: dict,
    tpl_counter: Counter,
    valid_titles: set[str] | None = None,
) -> tuple[str, bool]:
    """Convert MediaWiki wikitext into Naiad FORMAT.md (db45034) Markdown. Returns (md_text, is_redirect)."""
    raw = wikitext or ""

    # Per-page spambot quarantine
    if is_spam_page(title, meta.get("author", ""), raw):
        stats["spam_pages_skipped"] = stats.get("spam_pages_skipped", 0) + 1
        return "", False

    # Detect redirect (multilingual, with dangling-redirect guard when valid_titles is supplied)
    m_redir = re.match(
        r"^\s*#(?:REDIRECT|WEITERLEITUNG|REDIRECCI[ÓO]N|REDIRECTION|REDIRECIONAMENTO|RINVIA|PATRZ|TILV[ÍI]SUN|ПЕРЕНАПРАВЛЕНИЕ|重定向|DASWIRYA|ATH-SHEÒLADH|PŘESMĚRUJ|PRESMERUJ|DOORVERWIJZING)\s*:?\s*\[\[([^\]|#]+)",
        raw,
        re.I,
    )
    if m_redir:
        target = safe_naiad_title(subwiki, m_redir.group(1))
        is_dangling = bool(valid_titles is not None and (not target or target.lower() not in valid_titles))
        if is_dangling:
            stats["dangling_redirects_flagged"] = stats.get("dangling_redirects_flagged", 0) + 1
            fm_lines = []
            if meta.get("full_frontmatter"):
                if meta.get("source_url"):
                    fm_lines.append(f"source: {meta['source_url']}")
                fm_lines.append(f"license: {meta.get('license', 'CC-BY-SA-4.0')}")
            if meta.get("rev_id"):
                fm_lines.append(f"source_rev: {meta['rev_id']}")
            fm_lines.append("quality: [broken-redirect]")
            return (
                _render_slim_fm(fm_lines)
                + f"> [!note] Unresolved Redirect\n"
                + f"> Original wiki redirected to `[[{target or m_redir.group(1)}]]`, which is absent from this archived dump.\n",
                False,
            )
        fm_lines = []
        if meta.get("full_frontmatter"):
            if meta.get("source_url"):
                fm_lines.append(f"source: {meta['source_url']}")
            fm_lines.append(f"license: {meta.get('license', 'CC-BY-SA-4.0')}")
        if meta.get("rev_id"):
            fm_lines.append(f"source_rev: {meta['rev_id']}")
        fm_lines.append("tags: [redirect]")
        return _render_slim_fm(fm_lines) + f"Redirect to [[{target or m_redir.group(1)}]].\n", True

    # Track raw HTML presence before cleaning
    if re.search(r"<(?:div|span|table|font|center|style|script)\b", raw, re.I):
        stats["pages_with_raw_html"] += 1

    # Zip-bomb / repetitive vandalism guard: detect massive repetitive blobs (>100KB compressing >20:1)
    raw_bytes_enc = raw.encode("utf-8", errors="ignore")
    if len(raw_bytes_enc) > 100_000:
        import zlib
        z_len = len(zlib.compress(raw_bytes_enc[:200_000], level=1))
        if z_len / min(len(raw_bytes_enc), 200_000) < 0.05:
            stats["vandalism_bombs_skipped"] = stats.get("vandalism_bombs_skipped", 0) + 1
            return "", False

    # Preserve <syntaxhighlight>, <source>, and <pre> blocks as fenced Markdown code placeholders
    # so technical wikis (Esolang, postmarketOS, etc.) retain intact code examples!
    code_placeholders: list[str] = []
    def _stash_code(m):
        attrs = m.group(1) or ""
        body_c = html_mod.unescape(m.group(2)).strip("\n")
        mlang = re.search(r'lang\s*=\s*["\']?([a-zA-Z0-9_+#.-]+)', attrs, re.I)
        lang = mlang.group(1).lower() if mlang else ""
        if lang in ("text", "plain"):
            lang = ""
        idx = len(code_placeholders)
        code_placeholders.append(f"\n```{lang}\n{body_c}\n```\n")
        return f"\n@@CODEBLOCK_{idx}@@\n"

    raw = re.sub(r"<(?:syntaxhighlight|source)\b([^>]*)>(.*?)</(?:syntaxhighlight|source)>", _stash_code, raw, flags=re.S | re.I)
    raw = re.sub(r"<pre\b([^>]*)>(.*?)</pre>", _stash_code, raw, flags=re.S | re.I)

    # Pre-convert <gallery>...</gallery> blocks into clean ![[File]] embeds + scoped captions
    def _convert_gallery(m):
        g_lines = []
        for gl in m.group(1).splitlines():
            gl = gl.strip()
            if not gl:
                continue
            parts = gl.split("|", 1)
            fname = re.sub(
                r"^(?:File|Image|Datei|Fichier|Archivo|Ficheiro|Imagem|Biliþ|Restren|Файл|Изображение|文件|圖像|图像|Plik):",
                "",
                parts[0].strip(),
                flags=re.I,
            ).strip().replace(" ", "_")
            if not fname:
                continue
            cap = parts[1].strip() if len(parts) > 1 else ""
            if cap:
                # Use bare Naiad wikilinks inside gallery captions
                cap = re.sub(
                    r"\[\[([^\]|]+)(?:\|([^\]]+))?\]\]",
                    lambda lm: format_bare_wikilink(subwiki, lm.group(1).split("#", 1)[0], lm.group(2) or lm.group(1)) or (lm.group(2) or lm.group(1)),
                    cap,
                )
            g_lines.append(f"![[{fname}]]" + (f"\n_{cap}_" if cap else ""))
            stats["media_embeds"] += 1
        return "\n" + "\n\n".join(g_lines) + "\n" if g_lines else ""

    raw = re.sub(r"<gallery\b[^>]*>(.*?)</gallery>", _convert_gallery, raw, flags=re.S | re.I)

    # Extract Fandom Portable Infoboxes `<infobox>...</infobox>` as FORMAT.md Obsidian callouts
    infobox_blocks = []
    def _extract_portable_ib(m):
        ib_xml = m.group(0)
        kv = []
        ib_title = title
        tm = re.search(r"<title[^>]*>.*?<default>(.*?)</default>.*?</title>", ib_xml, re.S | re.I)
        if tm:
            t_clean = re.sub(r"<[^>]+>", "", tm.group(1)).strip()
            if t_clean:
                ib_title = t_clean
        for dm in re.finditer(r"<data[^>]*source=[\"']([^\"']+)[\"'][^>]*>(.*?)</data>", ib_xml, re.S | re.I):
            k = dm.group(1).strip()
            lbl = re.search(r"<label>(.*?)</label>", dm.group(2), re.S | re.I)
            val = re.search(r"<default>(.*?)</default>", dm.group(2), re.S | re.I)
            key = (lbl.group(1) if lbl else k).strip()
            vtxt = re.sub(r"<[^>]+>", "", val.group(1) if val else dm.group(2)).strip()
            if vtxt:
                kv.append((key, vtxt[:200]))
        if kv:
            infobox_blocks.append(_format_callout_box("infobox", ib_title, kv))
        return ""

    raw = re.sub(r"<infobox\b[^>]*>.*?</infobox>", _extract_portable_ib, raw, flags=re.S | re.I)

    # Extract <ref>...</ref> footnotes
    refs: list[str] = []
    def _extract_ref(m):
        body_r = m.group(1).strip()
        if not body_r:
            return ""
        refs.append(body_r)
        return f"[^{len(refs)}]"

    raw = re.sub(r"<ref\b[^>]*/>", "", raw, flags=re.I)
    raw = re.sub(r"<ref\b[^>]*>(.*?)</ref>", _extract_ref, raw, flags=re.S | re.I)

    # Parse with mwparserfromhell (skip AST on ultra-large pages >250KB to keep O(n))
    if len(raw) > 250_000:
        stats["large_pages_fast_path"] = stats.get("large_pages_fast_path", 0) + 1
        code = None
    else:
        try:
            code = mwparserfromhell.parse(raw)
        except Exception:
            stats["parse_errors"] += 1
            code = None

    tags: list[str] = []
    quality_flags: list[str] = []
    nav_boxes: list[str] = []

    if code is not None:
        # 1. Process templates
        for tpl in list(code.filter_templates(recursive=False)):
            tname = str(tpl.name).strip()
            tlow = tname.lower().replace("_", " ")
            tpl_counter[tlow] += 1

            if (
                tlow.startswith(("infobox", "info ", "инфобокс", "карточка", "device"))
                or tlow in ("character", "weapon", "item", "location", "episode", "taxobox", "speciesbox", "language", "esolang", "box", "countryball", "球信息框", "信息框")
            ):
                kv = [("type", tname)]
                ib_heading = title
                for p in tpl.params:
                    pk = str(p.name).strip()
                    pv = p.value.strip_code().strip()
                    if pv and not pk.isdigit():
                        if pk.lower() in ("name", "title", "nom", "название", "名称"):
                            ib_heading = re.sub(r"\s+", " ", pv)[:120]
                        kv.append((pk, pv))
                if len(kv) > 1:
                    infobox_blocks.append(_format_callout_box("infobox", ib_heading, kv))
                try:
                    code.remove(tpl)
                except ValueError:
                    pass
                stats["templates_harmonized"] += 1
            elif tlow in ("voir", "aller", "faire", "acheter", "manger", "sortir", "dormir", "représentation", "listing", "see", "do", "buy", "eat", "drink", "sleep"):
                # Wikivoyage structured travel listing -> clean Markdown item
                def _tp(*keys):
                    for k in keys:
                        if tpl.has(k):
                            v = tpl.get(k).value.strip_code().strip()
                            if v:
                                return re.sub(r"\s+", " ", v)
                    return ""
                lname = _tp("nom", "name", "1")
                laddr = _tp("adresse", "address")
                lurl = _tp("url")
                lhours = _tp("horaire", "hours")
                lprice = _tp("prix", "price")
                ldesc = _tp("description", "content")
                parts_l = []
                if lname:
                    parts_l.append(f"**{lname}**" + (f" ([web]({lurl}))" if lurl and lurl.startswith(("http://", "https://")) else ""))
                if laddr:
                    parts_l.append(laddr)
                if lhours:
                    parts_l.append(f"*{lhours}*")
                if lprice:
                    parts_l.append(lprice)
                if ldesc:
                    parts_l.append(ldesc)
                repl = (" — ".join(parts_l)) if parts_l else ""
                try:
                    code.replace(tpl, repl)
                except ValueError:
                    pass
                stats["templates_harmonized"] += 1
            elif tlow.startswith("navbox") or tlow.startswith("sidebar"):
                n_title = tname.replace("Navbox", "").strip() or "Navigation"
                nav_boxes.append(f"> [!navbox] {n_title}")
                try:
                    code.remove(tpl)
                except ValueError:
                    pass
                stats["templates_harmonized"] += 1
            elif tlow in ("stub", "citation needed", "cn", "unreferenced", "cleanup", "refimprove", "disambig", "disambiguation", "ébauche"):
                quality_flags.append(tlow.replace(" ", "-"))
                try:
                    code.remove(tpl)
                except ValueError:
                    pass
                stats["templates_harmonized"] += 1
            elif tlow in ("main", "see also", "further", "article détaillé", "loupe"):
                targets = [str(p.value).strip() for p in tpl.params if str(p.value).strip()]
                repl = f"> *{tname.capitalize()}:* " + ", ".join(format_bare_wikilink(subwiki, x, x) or x for x in targets[:5]) + "\n"
                try:
                    code.replace(tpl, repl)
                except ValueError:
                    pass
                stats["templates_harmonized"] += 1
            elif tlow.startswith("cite ") or tlow in ("citation", "sfn", "lien web"):
                parts = []
                for k in ("author", "last", "auteur", "title", "titre", "work", "website", "site", "publisher", "date", "year", "url"):
                    if tpl.has(k):
                        v = tpl.get(k).value.strip_code().strip()
                        if v:
                            parts.append(v)
                try:
                    code.replace(tpl, " — ".join(parts) if parts else "")
                except ValueError:
                    pass
                stats["templates_harmonized"] += 1
            elif (
                tlow in ("reflist", "references", "clear", "toc", "notoc", "forcetoc", "short description", "defaultsort")
                or tlow.startswith(("defaultsort:", "デフォルトソート:", "displaytitle:", "short description"))
            ):
                try:
                    code.remove(tpl)
                except ValueError:
                    pass
                stats["templates_harmonized"] += 1
            else:
                stats["templates_unmapped"] += 1
                try:
                    code.remove(tpl)
                except ValueError:
                    pass

        # 2. Process wikilinks (Categories -> global FORMAT.md tags, Files -> embeds, internal links)
        for wl in list(code.filter_wikilinks(recursive=False)):
            target_raw = str(wl.title).strip()
            tlow = target_raw.lower()
            if tlow.startswith((
                "category:", "kategorie:", "categorie:", "catégorie:", "categoría:", "categoria:", "flocc:", "klass:",
                "категория:", "分類:", "分类:", "kategoria:", "flokkur:", "jamii:", "roinn-seòrsa:",
                "bólkur:", "kategorija:",
            )):
                cat_name = target_raw.split(":", 1)[1].split("|")[0].strip()
                if cat_name:
                    if MAINT_CAT_RE.search(cat_name):
                        quality_flags.append("maint-" + re.sub(r"\s+", "-", cat_name.lower())[:40])
                    else:
                        ct = _clean_tag_name(cat_name)
                        if ct:
                            tags.append(ct)
                try:
                    code.remove(wl)
                except ValueError:
                    pass
            elif tlow.startswith((
                "file:", "image:", "biliþ:", "datei:", "bild:", "fichier:", "archivo:", "ficheiro:", "imagem:",
                "restren:", "файл:", "изображение:", "文件:", "圖像:", "图像:", "plik:", "mynd:",
                "picha:", "faidhle:", "stampa:", "immagine:", "soubor:", "obrázek:", "bestand:", "afbeelding:",
            )):
                fname = target_raw.split(":", 1)[1].strip().replace(" ", "_")
                opts = str(wl.text or "").split("|") if wl.text else []
                width = ""
                align = ""
                caption = ""
                for o in opts:
                    os_ = o.strip()
                    if re.match(r"^\d+px$", os_, re.I):
                        width = os_[:-2]
                    elif os_.lower() in ("left", "right", "links", "rechts", "vlevo", "vpravo"):
                        align = "left" if os_.lower() in ("left", "links", "vlevo") else "right"
                    elif os_.lower() not in ("thumb", "thumbnail", "frame", "frameless", "center", "none", "border", "vignette", "мини", "miniatur", "mini", "náhled", "hochkant"):
                        caption = os_
                emb = f"![[{fname}" + (f"|{width}" if width else "") + (f"|{align}" if align else "") + "]]"
                if caption:
                    emb += f"\n_{caption}_"
                try:
                    code.replace(wl, "\n" + emb + "\n")
                except ValueError:
                    pass
                stats["media_embeds"] += 1
            elif ":" in target_raw and target_raw.split(":", 1)[0].lower() in ("en", "fr", "de", "es", "ja", "zh", "ru", "pt", "kw", "w", "commons", "wikipedia"):
                prefix, rest = target_raw.split(":", 1)
                if len(prefix) == 2 and not wl.text:
                    try:
                        code.remove(wl)
                    except ValueError:
                        pass
                else:
                    lbl = str(wl.text).strip() if wl.text else rest
                    try:
                        code.replace(wl, f"[[{prefix.lower()}wiki/{rest}|{lbl}]]")
                    except ValueError:
                        pass
            else:
                base_target = target_raw.split("#", 1)[0]
                if "{{PAGENAME}}" in base_target or "{{FULLPAGENAME}}" in base_target:
                    try:
                        code.remove(wl)
                    except ValueError:
                        pass
                    continue
                lbl = str(wl.text).strip() if wl.text else target_raw
                wl_out = format_bare_wikilink(subwiki, base_target, lbl)
                if wl_out:
                    try:
                        code.replace(wl, wl_out)
                    except ValueError:
                        pass

        # 3. Convert headings
        for hd in list(code.filter_headings()):
            lvl = max(1, min(6, hd.level))
            htxt = hd.title.strip_code().strip()
            try:
                code.replace(hd, f"\n{'#' * lvl} {htxt}\n")
            except ValueError:
                pass

        body = str(code)
    else:
        body = raw

    # Convert MediaWiki tables (pass subwiki for clean cell wikilinks)
    body = re.sub(r"\{\|.*?\|\}", lambda m: "\n" + convert_mw_table(m.group(0), subwiki) + "\n", body, flags=re.S)

    # IMPORTANT ORDERING FIX:
    # Convert MediaWiki lists BEFORE converting '''bold''' / ''italic'' to ** / *,
    # otherwise **Title** at start-of-line gets mangled into a bullet `- Title**`!
    body = re.sub(r"(?m)^\*\*\*+\s*", "    - ", body)
    body = re.sub(r"(?m)^\*\*\s*", "  - ", body)
    body = re.sub(r"(?m)^\*\s*", "- ", body)
    body = re.sub(r"(?m)^##(?![#\s])", "  1. ", body)
    body = re.sub(r"(?m)^#(?![#\s])", "1. ", body)
    # Convert MediaWiki leading `:` definition indents (common on CJK wikis like ShoutWiki) into clean paragraphs
    body = re.sub(r"(?m)^:+\s*", "", body)

    # Now convert bold+italic (`'''''`), bold (`'''`), and italic (`''`) cleanly
    body = re.sub(r"'''''(.+?)'''''", r"***\1***", body)
    body = re.sub(r"'''(.+?)'''", r"**\1**", body)
    body = re.sub(r"''(.+?)''", r"*\1*", body)

    # Convert external links `[https://... Label]`
    body = re.sub(r"\[(https?://[^\s\]]+)\s+([^\]]+)\]", r"[\2](\1)", body)
    # Strip remaining HTML tags & magic words
    body = re.sub(r"__[A-Z]+__", "", body)
    body = re.sub(r"<!--.*?-->", "", body, flags=re.S)
    body = re.sub(r"<[^>]+>", "", body)
    body = html_mod.unescape(body)

    # Restore preserved fenced code blocks
    for idx, cblock in enumerate(code_placeholders):
        body = body.replace(f"@@CODEBLOCK_{idx}@@", cblock)

    body = re.sub(r"\n{3,}", "\n\n", body).strip()

    # Cap tags to Naiad's 500-tag limit (clean global tag names per FORMAT.md db45034)
    tags = list(dict.fromkeys(tags))[:100]
    quality_flags = list(dict.fromkeys(quality_flags))[:20]

    # Assemble Naiad FORMAT.md document (slim frontmatter by default: inherit source/license from d/source/<slug>)
    fm_lines: list[str] = []
    if meta.get("full_frontmatter"):
        if meta.get("source_url"):
            fm_lines.append(f"source: {meta['source_url']}")
        fm_lines.append(f"license: {meta.get('license', 'CC-BY-SA-4.0')}")
    if meta.get("author"):
        fm_lines.append(f"author: {meta['author']}")
    if meta.get("rev_id"):
        fm_lines.append(f"source_rev: {meta['rev_id']}")
    if meta.get("rev_date"):
        fm_lines.append(f"source_date: {meta['rev_date']}")
    if tags:
        fm_lines.append("tags:")
        for tg in tags:
            fm_lines.append(f"  - {tg}")
    if quality_flags:
        fm_lines.append("quality:")
        for qf in quality_flags:
            fm_lines.append(f"  - {qf}")
    out: list[str] = []
    if fm_lines:
        out.append("---")
        out.extend(fm_lines)
        out.append("---")
    if infobox_blocks:
        out.append("\n\n".join(infobox_blocks))
        out.append("")
    out.append(body)
    if refs:
        # Avoid duplicate ## References heading when the page already contains one
        if not re.search(r"(?im)^#{1,3}\s+(?:references|notes|footnotes|quellen|参考文献)\b", body):
            out.append("\n## References")
        else:
            out.append("")
        for i, rf in enumerate(refs[:100], 1):
            clean_rf = re.sub(r"\s+", " ", mwparserfromhell.parse(rf).strip_code()).strip()
            if clean_rf:
                out.append(f"[^{i}]: {clean_rf[:400]}")
    if nav_boxes:
        out.append("\n" + "\n".join(dict.fromkeys(nav_boxes[:10])))
    out.append("")
    return "\n".join(out), False


def open_xml_stream(path: Path):
    """Return a binary stream for .xml, .bz2, .gz, .zst, or extracted .7z XML dump."""
    name = path.name.lower()
    if name.endswith(".bz2"):
        return bz2.open(path, "rb"), None
    if name.endswith(".gz"):
        return gzip.open(path, "rb"), None
    if name.endswith(".zst"):
        dctx = zstd.ZstdDecompressor(max_window_size=1 << 31)
        raw_f = open(path, "rb")
        return dctx.stream_reader(raw_f), raw_f
    if name.endswith(".7z"):
        # Extract largest .xml inside a temp subdir next to archive
        ex_dir = path.parent / (path.stem + "_extracted")
        ex_dir.mkdir(exist_ok=True)
        subprocess.run(["7z", "e", "-y", f"-o{ex_dir}", str(path), "*.xml", "*.xml.zst"], check=False, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        xmls = sorted(list(ex_dir.glob("*.xml")) + list(ex_dir.glob("*.xml.zst")), key=lambda p: -p.stat().st_size)
        if not xmls:
            # Try full extraction
            subprocess.run(["7z", "x", "-y", f"-o{ex_dir}", str(path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            xmls = sorted(list(ex_dir.rglob("*.xml")) + list(ex_dir.rglob("*.xml.zst")), key=lambda p: -p.stat().st_size)
        if not xmls:
            raise RuntimeError(f"No XML file found inside {path}")
        return open_xml_stream(xmls[0])
    return open(path, "rb"), None


def import_mediawiki_xml(spec: dict, work_dir: Path, md_root: Path) -> dict:
    subwiki = spec["slug"]
    dl_path = work_dir / "downloads" / spec["filename"]
    t_dl, dl_bytes = download_file(spec["url"], dl_path)

    t0 = time.perf_counter()
    stream, extra_fh = open_xml_stream(dl_path)
    t_extract = time.perf_counter() - t0

    t_conv0 = time.perf_counter()
    stats = {
        "total_xml_pages": 0, "duplicate_page_blocks_deduped": 0,
        "mainspace_written": 0, "redirects_written": 0,
        "categories_written": 0, "templates_seen": 0, "files_seen": 0,
        "other_ns_skipped": 0, "empty_or_invalid_title": 0, "parse_errors": 0,
        "pages_with_raw_html": 0, "templates_harmonized": 0, "templates_unmapped": 0,
        "media_embeds": 0, "max_page_bytes": 0,
    }
    tpl_counter: Counter = Counter()
    max_pages = spec.get("max_pages", 3000)
    # WikiTeam history XML dumps often emit one <page> block per revision; track newest revision per title.
    latest_mainspace: dict[str, tuple[str, int, str, str, str, str]] = {}  # nt -> (ts, rid_int, rid, author, title, text)
    latest_categories: dict[str, tuple[str, str, str]] = {}

    try:
        try:
            context = ET.iterparse(stream, events=("end",))
            for _, elem in context:
                tag = elem.tag.rsplit("}", 1)[-1]
                if tag != "page":
                    continue
                stats["total_xml_pages"] += 1
                title = ""
                ns = 0
                latest_rev = ("", "", "", "")  # (rev_id, timestamp, author, text)
                best_key = ("", -1)
                for child in elem:
                    ctag = child.tag.rsplit("}", 1)[-1]
                    if ctag == "title":
                        title = child.text or ""
                    elif ctag == "ns":
                        try:
                            ns = int(child.text or 0)
                        except ValueError:
                            ns = 0
                    elif ctag == "revision":
                        rid, rts, rauth, rtxt = "", "", "", ""
                        for rc in child:
                            rctag = rc.tag.rsplit("}", 1)[-1]
                            if rctag == "id":
                                rid = rc.text or ""
                            elif rctag == "timestamp":
                                rts = rc.text or ""
                            elif rctag == "contributor":
                                for cc in rc:
                                    if cc.tag.rsplit("}", 1)[-1] in ("username", "ip"):
                                        rauth = cc.text or ""
                            elif rctag == "text":
                                rtxt = rc.text or ""
                        try:
                            rid_int = int(rid)
                        except ValueError:
                            rid_int = 0
                        if (rts, rid_int) >= best_key:
                            best_key = (rts, rid_int)
                            latest_rev = (rid, rts, rauth, rtxt)
                elem.clear()

                if ns == 10:
                    stats["templates_seen"] += 1
                    continue
                if ns == 6:
                    stats["files_seen"] += 1
                    continue
                if ns == 14:
                    cname = title.split(":", 1)[1] if ":" in title else title
                    clean_cat = _clean_tag_name(cname)
                    nt = f"t/{clean_cat}" if clean_cat else None
                    if nt and (nt in latest_categories or len(latest_categories) < 500):
                        if nt in latest_categories:
                            stats["duplicate_page_blocks_deduped"] += 1
                        if nt not in latest_categories or latest_rev[1] >= latest_categories[nt][0]:
                            latest_categories[nt] = (latest_rev[1], cname, latest_rev[3])
                    continue
                if ns != 0:
                    stats["other_ns_skipped"] += 1
                    continue

                nt = safe_naiad_title(subwiki, title)
                if not nt:
                    stats["empty_or_invalid_title"] += 1
                    continue

                try:
                    rid_int = int(latest_rev[0])
                except ValueError:
                    rid_int = 0
                if nt in latest_mainspace:
                    stats["duplicate_page_blocks_deduped"] += 1
                    prev = latest_mainspace[nt]
                    if (latest_rev[1], rid_int) >= (prev[0], prev[1]):
                        latest_mainspace[nt] = (latest_rev[1], rid_int, latest_rev[0], latest_rev[2], title, latest_rev[3])
                elif len(latest_mainspace) < max_pages:
                    latest_mainspace[nt] = (latest_rev[1], rid_int, latest_rev[0], latest_rev[2], title, latest_rev[3])
        except ET.ParseError as pe:
            if not latest_mainspace:
                raise
            stats["parse_errors"] += 1
            stats["xml_truncated_recovered"] = str(pe)
            print(f"    [warn] recovered {len(latest_mainspace):,} pages before XML truncation ({pe})", flush=True)

        # Write deduplicated global tag pages (`t/<Name>.md` -> Naiad `t:<Name>` per FORMAT.md ccad675)
        full_fm = bool(spec.get("_full_frontmatter"))
        for nt, (_ts, cname, ctxt) in latest_categories.items():
            out_p = md_root / (nt + ".md")
            out_p.parent.mkdir(parents=True, exist_ok=True)
            fm_hdr = f"---\nlicense: {spec['license']}\n---\n" if full_fm else ""
            out_p.write_text(f"{fm_hdr}# {cname}\n\n{ctxt[:1000]}\n", encoding="utf-8")
            stats["categories_written"] += 1

        # Build set of valid non-spam imported targets for dangling-redirect detection
        valid_titles = {k.lower() for k in latest_mainspace.keys()}

        # Convert & write deduplicated latest mainspace pages (parallelized across CPU cores)
        workers = max(1, int(spec.get("_workers", 1)))
        items_list = [
            (nt, rts, rid, rauth, title, rtxt)
            for nt, (rts, _rid_int, rid, rauth, title, rtxt) in latest_mainspace.items()
        ]
        if workers > 1 and len(items_list) >= 200:
            chunk_sz = max(100, min(400, len(items_list) // (workers * 4) + 1))
            chunks = [
                (subwiki, spec["base_url"], spec["license"], valid_titles, str(md_root), items_list[i : i + chunk_sz], full_fm)
                for i in range(0, len(items_list), chunk_sz)
            ]
            with ProcessPoolExecutor(max_workers=workers) as ex:
                for c_stats, c_tpl in ex.map(_mw_convert_chunk, chunks):
                    for k, v in c_stats.items():
                        if k == "max_page_bytes":
                            stats[k] = max(stats.get(k, 0), v)
                        else:
                            stats[k] = stats.get(k, 0) + v
                    tpl_counter.update(c_tpl)
        else:
            c_stats, c_tpl = _mw_convert_chunk(
                (subwiki, spec["base_url"], spec["license"], valid_titles, str(md_root), items_list, full_fm)
            )
            for k, v in c_stats.items():
                if k == "max_page_bytes":
                    stats[k] = max(stats.get(k, 0), v)
                else:
                    stats[k] = stats.get(k, 0) + v
            tpl_counter.update(c_tpl)
    finally:
        try:
            stream.close()
        except Exception:
            pass
        if extra_fh is not None:
            try:
                extra_fh.close()
            except Exception:
                pass
    t_conv = time.perf_counter() - t_conv0
    stats["top_unmapped_templates"] = tpl_counter.most_common(12)
    return {
        "slug": subwiki, "name": spec["name"], "archetype": spec["archetype"],
        "format": spec["format"], "license": spec["license"], "archive_url": spec["url"],
        "download_bytes": dl_bytes, "download_s": round(t_dl, 3),
        "extract_s": round(t_extract, 3), "convert_s": round(t_conv, 3),
        "stats": stats,
    }


def _mw_convert_chunk(args):
    """Top-level worker for parallel MediaWiki conversion + direct disk write."""
    if len(args) == 7:
        subwiki, base_url, license_spdx, valid_titles, md_root_str, items, full_fm = args
    else:
        subwiki, base_url, license_spdx, valid_titles, md_root_str, items = args
        full_fm = False
    md_root = Path(md_root_str)
    base_clean = base_url.rstrip("/") + "/wiki/"
    lstats = {
        "mainspace_written": 0, "redirects_written": 0, "parse_errors": 0,
        "pages_with_raw_html": 0, "templates_harmonized": 0, "templates_unmapped": 0,
        "media_embeds": 0, "max_page_bytes": 0,
    }
    ltpl: Counter = Counter()
    for nt, rts, rid, rauth, title, rtxt in items:
        meta = {
            "source_url": base_clean + urllib.parse.quote(title.replace(" ", "_")),
            "license": license_spdx,
            "rev_id": rid,
            "rev_date": rts,
            "author": rauth,
            "full_frontmatter": full_fm,
        }
        md, is_redir = convert_wikitext_to_naiad(subwiki, title, rtxt, meta, lstats, ltpl, valid_titles=valid_titles)
        if not md:
            continue
        md_bytes = len(md.encode("utf-8"))
        if md_bytes > lstats["max_page_bytes"]:
            lstats["max_page_bytes"] = md_bytes
        out_p = md_root / (nt + ".md")
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(md, encoding="utf-8")
        if is_redir:
            lstats["redirects_written"] += 1
        else:
            lstats["mainspace_written"] += 1
    return lstats, ltpl


def convert_dokuwiki_to_naiad(subwiki: str, rel_page: str, txt: str, spec: dict) -> str:
    body = txt
    # Preserve DokuWiki <code [lang] [filename]>...</code> and <file ...>...</file> as fenced code blocks
    dw_codes: list[str] = []
    def _stash_dw_code(m):
        hdr = (m.group(1) or "").strip()
        lang = hdr.split()[0].lower() if hdr else ""
        if lang in ("-", "text", "plain", "none"):
            lang = ""
        body_c = m.group(2).strip("\n")
        idx = len(dw_codes)
        dw_codes.append(f"\n```{lang}\n{body_c}\n```\n")
        return f"\n@@DWCODE_{idx}@@\n"

    body = re.sub(r"<(?:code|file)\b([^>]*)>(.*?)</(?:code|file)>", _stash_dw_code, body, flags=re.S | re.I)

    # Strip DokuWiki control macros like ~~NOCACHE~~, ~~NOTOC~~, %%...%%, <WRAP ...>, <color ...>, <nowiki>
    body = re.sub(r"~~[A-Z0-9_: -]+~~", "", body)
    body = re.sub(r"%%(.*?)%%", r"`\1`", body, flags=re.S)
    body = re.sub(r"</?(?:WRAP|color|nowiki)\b[^>]*>", "", body, flags=re.I)
    # Convert DokuWiki structured data plugin blocks (---- datatable/dataentry ... ----) to Obsidian callout
    def _dw_datablock(m):
        kind_d = m.group(1).strip()
        kv = []
        for ln in m.group(2).splitlines():
            if ":" in ln:
                k, v = ln.split(":", 1)
                if k.strip() and v.strip():
                    kv.append((k.strip(), v.strip()))
        return _format_callout_box("infobox", kind_d, kv) if kv else ""
    body = re.sub(r"(?ms)^----\s*(data(?:entry|table|list)[^\n-]*)\s*----\s*\n(.*?)\n----\s*$", _dw_datablock, body)
    # Headings: ====== H1 ====== down to == H5 ==
    for eqs, hashes in [(6, "#"), (5, "##"), (4, "###"), (3, "####"), (2, "#####")]:
        pat = r"(?m)^" + ("=" * eqs) + r"\s*(.+?)\s*" + ("=" * eqs) + r"\s*$"
        body = re.sub(pat, rf"{hashes} \1", body)
    # DokuWiki lists (2-space indented `*` or `-`) -> standard Markdown lists
    body = re.sub(r"(?m)^ {4,}\*\s+", "  - ", body)
    body = re.sub(r"(?m)^ {2,3}\*\s+", "- ", body)
    body = re.sub(r"(?m)^ {4,}-\s+", "  1. ", body)
    body = re.sub(r"(?m)^ {2,3}-\s+", "1. ", body)
    # Line break `\\ ` -> newline
    body = re.sub(r"\\\\(?:\s|$)", "\n", body)
    # Monospace ''text'' -> `text`
    body = re.sub(r"''([^'\n]+?)''", r"`\1`", body)
    # Italic //text// (avoid http://)
    body = re.sub(r"(?<!:)//(.+?)//", r"*\1*", body)
    # Clean <del> -> ~~...~~ and drop raw <sub>/<sup> tags cleanly
    body = re.sub(r"<del>(.*?)</del>", r"~~\1~~", body, flags=re.I)
    body = re.sub(r"</?(?:sub|sup)>", "", body, flags=re.I)
    # Internal links [[ns:page|label]] or [[page]]
    def _dw_link(m):
        inner = m.group(1)
        if inner.startswith(("http://", "https://")):
            if "|" in inner:
                u, l = inner.split("|", 1)
                return f"[{l.strip()}]({u.strip()})"
            return inner
        if "|" in inner:
            t, l = inner.split("|", 1)
        else:
            t, l = inner, inner
        # Handle DokuWiki interwiki shortcuts like `doku>DokuWiki`
        if ">" in t:
            t = t.split(">", 1)[1]
            if ">" in l:
                l = l.split(">", 1)[1]
        nt = safe_naiad_title(subwiki, t.replace(":", "/"))
        return f"[[{nt}|{l.strip()}]]" if nt else l.strip()
    body = re.sub(r"\[\[([^\]]+)\]\]", _dw_link, body)
    # Images {{img.png|caption}} (skip plugin macros like {{section>...}} or {{page>...}})
    def _dw_media(m):
        inner = m.group(1).strip()
        if ">" in inner or inner.startswith(("topic", "tag", "indexmenu", "nspages")):
            return ""
        return f"![[{inner.replace(':', '_')}]]"
    body = re.sub(r"\{\{\s*:?([^}|?]+?)(?:\?[^}|]*)?(?:\|([^}]*))?\s*\}\}", _dw_media, body)
    # DokuWiki tables (^ header ^ / | cell | including mixed ^ header | cell | rows)
    lines_out = []
    in_tbl = False
    for line in body.splitlines():
        s = line.strip()
        if (s.startswith("^") or s.startswith("|")) and (s.endswith("^") or s.endswith("|")) and len(s) >= 3:
            cells = [c.strip() for c in re.split(r"[\^|]", s)[1:-1]]
            if cells:
                lines_out.append("| " + " | ".join(cells) + " |")
                if not in_tbl:
                    lines_out.append("| " + " | ".join(["---"] * len(cells)) + " |")
                    in_tbl = True
                continue
        in_tbl = False
        lines_out.append(line)
    body = "\n".join(lines_out)
    for idx, cblock in enumerate(dw_codes):
        body = body.replace(f"@@DWCODE_{idx}@@", cblock)
    body = re.sub(r"\n{3,}", "\n\n", body)
    fm_lines = []
    if spec.get("_full_frontmatter"):
        fm_lines.append(f"source: {spec['base_url']}/{rel_page}")
        fm_lines.append(f"license: {spec['license']}")
    fm_lines.append("tags: [dokuwiki]")
    return _render_slim_fm(fm_lines) + f"{body.strip()}\n"


def import_dokuwiki_ia(spec: dict, work_dir: Path, md_root: Path) -> dict:
    subwiki = spec["slug"]
    dl_path = work_dir / "downloads" / spec["filename"]
    t_dl, dl_bytes = download_file(spec["url"], dl_path)

    t0 = time.perf_counter()
    ex_dir = work_dir / "extracted" / subwiki
    if ex_dir.exists():
        shutil.rmtree(ex_dir)
    ex_dir.mkdir(parents=True, exist_ok=True)
    if dl_path.name.endswith(".7z"):
        subprocess.run(["7z", "x", "-y", f"-o{ex_dir}", str(dl_path)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    elif dl_path.name.endswith((".tar.gz", ".tgz", ".tar.zst")):
        if dl_path.name.endswith(".zst"):
            subprocess.run(["tar", "--zstd", "-xf", str(dl_path), "-C", str(ex_dir)], check=True)
        else:
            with tarfile.open(dl_path) as tf:
                tf.extractall(ex_dir)
    elif dl_path.name.endswith(".zip"):
        with zipfile.ZipFile(dl_path) as zf:
            zf.extractall(ex_dir)
    t_extract = time.perf_counter() - t0

    t_conv0 = time.perf_counter()
    stats = {"total_txt_files": 0, "mainspace_written": 0, "empty_or_invalid_title": 0, "max_page_bytes": 0}
    max_pages = spec.get("max_pages", 3000)
    include_prefixes = tuple(spec.get("include_prefixes") or ())

    # dokuwiki-dumper packs pages under pages/*.txt (or data/pages/*.txt)
    txt_files = [p for p in ex_dir.rglob("*.txt") if p.is_file() and "meta" not in p.parts and "attic" not in p.parts]
    for fp in sorted(txt_files):
        stats["total_txt_files"] += 1
        if stats["mainspace_written"] >= max_pages:
            continue
        rel = fp.relative_to(ex_dir)
        # Strip leading wrapper dirs like pages/
        parts = list(rel.parts)
        for drop in ("pages", "data"):
            if drop in parts:
                parts = parts[parts.index(drop) + 1 :]
        page_rel = "/".join(parts)[:-4]
        if include_prefixes and not page_rel.startswith(include_prefixes):
            continue
        nt = safe_naiad_title(subwiki, page_rel)
        if not nt:
            stats["empty_or_invalid_title"] += 1
            continue
        txt = fp.read_text(encoding="utf-8", errors="replace")
        if not txt.strip():
            continue
        md = convert_dokuwiki_to_naiad(subwiki, page_rel, txt, spec)
        stats["max_page_bytes"] = max(stats["max_page_bytes"], len(md.encode("utf-8")))
        out_p = md_root / (nt + ".md")
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(md, encoding="utf-8")
        stats["mainspace_written"] += 1

    t_conv = time.perf_counter() - t_conv0
    return {
        "slug": subwiki, "name": spec["name"], "archetype": spec["archetype"],
        "format": spec["format"], "license": spec["license"], "archive_url": spec["url"],
        "download_bytes": dl_bytes, "download_s": round(t_dl, 3),
        "extract_s": round(t_extract, 3), "convert_s": round(t_conv, 3),
        "stats": stats,
    }


def html_to_naiad_md(subwiki: str, title: str, html_str: str, spec: dict, src_path: str = "") -> str:
    soup = BeautifulSoup(html_str, "html.parser")
    for bad in soup.select(
        "script, style, nav, footer, header, .mw-editsection, .navbox, .metadata, "
        ".catlinks, #catlinks, .ambox, .mbox-text, .stub, .noprint, .mw-jump-link, .printfooter"
    ):
        bad.decompose()
    is_qa = spec.get("archetype") == "kiwix_zim_qa"
    src_u = f"{spec['base_url']}/{src_path.lstrip('/')}" if src_path else f"{spec['base_url']}/{urllib.parse.quote(title)}"
    tag_name = "stack-exchange" if is_qa else "kiwix-zim"
    fm_lines = []
    if is_qa or spec.get("_full_frontmatter"):
        fm_lines.append(f"source: {src_u}")
    if spec.get("_full_frontmatter"):
        fm_lines.append(f"license: {spec['license']}")
    fm_lines.append(f"tags: [{tag_name}]")
    lines = [_render_slim_fm(fm_lines).rstrip("\n"), f"# {title}", ""]
    body = soup.find("body") or soup
    for el in body.find_all(["h1", "h2", "h3", "h4", "p", "blockquote", "pre", "ul", "ol", "table"], recursive=True):
        if el.find_parent(["table", "ul", "ol", "blockquote", "pre"]):
            continue
        if el.name in ("h1", "h2", "h3", "h4"):
            lvl = int(el.name[1])
            t = el.get_text(" ", strip=True)
            # Deduplicate Stack Exchange ZIM answer-count headings like "1 answers 1" -> "1 Answer"
            m_ans = re.fullmatch(r"(\d+)\s+answers?\s+\1", t, re.I)
            if m_ans:
                n_a = int(m_ans.group(1))
                t = f"{n_a} {'Answer' if n_a == 1 else 'Answers'}"
            if t and t != title:
                lines.append(f"\n{'#' * lvl} {t}\n")
        elif el.name == "pre":
            code = el.get_text("\n", strip=False).strip("\n")
            if code:
                lines.append(f"```\n{code}\n```\n")
        elif el.name == "blockquote":
            qt = el.get_text(" ", strip=True)
            if qt:
                lines.append("\n".join(f"> {ln}" for ln in qt.splitlines()) + "\n")
        elif el.name == "p":
            # Rewrite internal <a> to bare Naiad wikilinks (FORMAT.md line 42)
            for a in el.find_all("a", href=True):
                href = a["href"]
                txt = a.get_text(strip=True)
                if not href.startswith(("http://", "https://", "#", "mailto:")):
                    target = urllib.parse.unquote(href.split("#")[0].lstrip("./"))
                    wl = format_bare_wikilink(subwiki, target, txt)
                    if wl and txt:
                        a.replace_with(wl)
            pt = el.get_text(" ", strip=True)
            if pt and not pt.startswith(("Add your text below this box.", "The metadata subpage is missing.")):
                lines.append(pt + "\n")
        elif el.name in ("ul", "ol"):
            for li in el.find_all("li", recursive=False):
                lt = li.get_text(" ", strip=True)
                if lt:
                    lines.append(f"- {lt}")
            lines.append("")
        elif el.name == "table":
            cls = " ".join(el.get("class") or [])
            if "infobox" in cls.lower():
                kv = []
                for tr in el.find_all("tr"):
                    th = tr.find("th")
                    td = tr.find("td")
                    if th and td:
                        kv.append((th.get_text(" ", strip=True), td.get_text(" ", strip=True)[:200]))
                if kv:
                    lines.append(_format_callout_box("infobox", title, kv) + "\n")
            else:
                trs = el.find_all("tr")
                if 1 < len(trs) <= 60:
                    rows = [[c.get_text(" ", strip=True).replace("|", "/")[:120] for c in tr.find_all(["th", "td"])] for tr in trs]
                    rows = [r for r in rows if r]
                    if rows:
                        nc = min(15, max(len(r) for r in rows))
                        if nc > 0:
                            hdr = (rows[0] + [""] * nc)[:nc]
                            lines.append("| " + " | ".join(hdr) + " |")
                            lines.append("| " + " | ".join(["---"] * nc) + " |")
                            for r in rows[1:]:
                                lines.append("| " + " | ".join((r + [""] * nc)[:nc]) + " |")
                            lines.append("")
    return "\n".join(lines).strip() + "\n"


def _zim_convert_chunk(args):
    """Top-level worker for parallel Kiwix ZIM HTML -> Markdown conversion + direct disk write."""
    subwiki, spec, md_root_str, batch = args
    md_root = Path(md_root_str)
    written = 0
    max_b = 0
    for item in batch:
        if len(item) == 4:
            nt, title, html_str, src_path = item
        else:
            nt, title, html_str = item
            src_path = ""
        md = html_to_naiad_md(subwiki, title, html_str, spec, src_path=src_path)
        mb = len(md.encode("utf-8"))
        if mb > max_b:
            max_b = mb
        out_p = md_root / (nt + ".md")
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(md, encoding="utf-8")
        written += 1
    return written, max_b


def import_kiwix_zim(spec: dict, work_dir: Path, md_root: Path) -> dict:
    from libzim.reader import Archive  # type: ignore

    subwiki = spec["slug"]
    dl_path = work_dir / "downloads" / spec["filename"]
    t_dl, dl_bytes = download_file(spec["url"], dl_path)

    t0 = time.perf_counter()
    zim = Archive(str(dl_path))
    t_extract = time.perf_counter() - t0

    t_conv0 = time.perf_counter()
    stats = {
        "total_zim_entries": zim.all_entry_count,
        "mainspace_written": 0,
        "redirects_written": 0,
        "dangling_redirects_flagged": 0,
        "non_html_skipped": 0,
        "max_page_bytes": 0,
    }
    max_pages = spec.get("max_pages", 2000)
    workers = max(1, int(spec.get("_workers", 1)))
    is_qa = spec.get("archetype") == "kiwix_zim_qa"
    pending_redirects: list[tuple[str, str]] = []
    valid_titles: set[str] = set()
    html_buf: list[tuple[str, str, str, str]] = []

    def _flush_html_buf():
        if not html_buf:
            return
        if workers > 1 and len(html_buf) >= 100:
            step = max(25, len(html_buf) // (workers * 2) + 1)
            chunks = [(subwiki, spec, str(md_root), html_buf[i : i + step]) for i in range(0, len(html_buf), step)]
            with ProcessPoolExecutor(max_workers=workers) as ex:
                for w_cnt, mb in ex.map(_zim_convert_chunk, chunks):
                    stats["mainspace_written"] += w_cnt
                    stats["max_page_bytes"] = max(stats["max_page_bytes"], mb)
        else:
            w_cnt, mb = _zim_convert_chunk((subwiki, spec, str(md_root), html_buf))
            stats["mainspace_written"] += w_cnt
            stats["max_page_bytes"] = max(stats["max_page_bytes"], mb)
        html_buf.clear()

    # Pass 1: prioritize substantive non-redirect HTML articles up to max_pages
    # so short-URL redirect namespaces (e.g. Stack Exchange a/<id>, q/<id>) never starve real content.
    for idx in range(zim.all_entry_count):
        if (stats["mainspace_written"] + len(html_buf)) >= max_pages:
            break
        entry = zim.get_entry_by_id(idx)
        path = entry.path
        if path.startswith(("_", "-", "I/", "M/", "X/")):
            stats["non_html_skipped"] += 1
            continue
        if is_qa:
            # Stack Exchange ZIMs store actual Q&A pages under questions/<id>/<slug>
            if not path.startswith("questions/") or path in ("questions/", "questions/index.html"):
                stats["non_html_skipped"] += 1
                continue
            if entry.is_redirect:
                stats["non_html_skipped"] += 1
                continue
        elif entry.is_redirect:
            if len(pending_redirects) < max_pages:
                tgt = entry.get_redirect_entry().title or entry.get_redirect_entry().path
                nt = safe_naiad_title(subwiki, entry.title or path)
                nt_t = safe_naiad_title(subwiki, tgt)
                if nt and nt_t:
                    pending_redirects.append((nt, nt_t))
            continue
        item = entry.get_item()
        if not item.mimetype.startswith("text/html"):
            stats["non_html_skipped"] += 1
            continue
        title = entry.title or path
        nt = safe_naiad_title(subwiki, title)
        if not nt or nt.lower() in valid_titles:
            continue
        html_str = bytes(item.content).decode("utf-8", errors="replace")
        valid_titles.add(nt.lower())
        html_buf.append((nt, title, html_str, path))
        if len(html_buf) >= 1200:
            _flush_html_buf()

    _flush_html_buf()

    # Pass 2: emit only resolved redirects pointing to imported mainspace pages (no broken-redirect flood)
    for nt, nt_t in pending_redirects:
        if nt.lower() in valid_titles:
            continue
        if nt_t.lower() in valid_titles:
            out_p = md_root / (nt + ".md")
            out_p.parent.mkdir(parents=True, exist_ok=True)
            fm_lines = [f"license: {spec['license']}"] if spec.get("_full_frontmatter") else []
            fm_lines.append("tags: [redirect]")
            out_p.write_text(
                _render_slim_fm(fm_lines) + f"Redirect to [[{nt_t}]].\n",
                encoding="utf-8",
            )
            stats["redirects_written"] += 1
            valid_titles.add(nt.lower())
        else:
            stats["dangling_redirects_flagged"] += 1

    t_conv = time.perf_counter() - t_conv0
    return {
        "slug": subwiki, "name": spec["name"], "archetype": spec["archetype"],
        "format": spec["format"], "license": spec["license"], "archive_url": spec["url"],
        "download_bytes": dl_bytes, "download_s": round(t_dl, 3),
        "extract_s": round(t_extract, 3), "convert_s": round(t_conv, 3),
        "stats": stats,
    }


def import_hf_parquet(spec: dict, work_dir: Path, md_root: Path) -> dict:
    subwiki = spec["slug"]
    dl_path = work_dir / "downloads" / spec["filename"]
    t_dl, dl_bytes = download_file(spec["url"], dl_path)

    t0 = time.perf_counter()
    tbl = pq.read_table(str(dl_path))
    t_extract = time.perf_counter() - t0

    t_conv0 = time.perf_counter()
    stats = {"total_rows": tbl.num_rows, "mainspace_written": 0, "max_page_bytes": 0}
    max_pages = spec.get("max_pages", 1500)
    cols = set(tbl.column_names)
    rows = tbl.slice(0, min(max_pages, tbl.num_rows)).to_pylist()

    for i, r in enumerate(rows):
        text = str(r.get("text") or r.get("content") or r.get("raw_content") or "").strip()
        if not text:
            continue
        title = str(r.get("title") or r.get("name") or r.get("page") or r.get("url", "").rsplit("/", 1)[-1] or "").strip()
        if not title:
            m_scp = re.search(r"(?m)^\s*Item\s*#:\s*([^\n\r]+)", text)
            if m_scp:
                title = m_scp.group(1).strip()[:80]
                if re.fullmatch(r"\d+", title) and re.search(rf"\bSCP-{title}\b", text[:1500]):
                    title = f"SCP-{title}"
            else:
                title = f"Page_{i}"
        # Convert basic Wikidot syntax if archetype is wikidot
        if spec.get("dialect") == "wikidot":
            text = re.sub(r"(?m)^\+{4}\s*", "#### ", text)
            text = re.sub(r"(?m)^\+{3}\s*", "### ", text)
            text = re.sub(r"(?m)^\+{2}\s*", "## ", text)
            text = re.sub(r"(?m)^\+\s*", "# ", text)
            text = re.sub(r"\[\[\[([^\]|]+)\|([^\]]+)\]\]\]", lambda m: f"[[{safe_naiad_title(subwiki, m.group(1)) or m.group(1)}|{m.group(2)}]]", text)
            text = re.sub(r"\[\[\[([^\]]+)\]\]\]", lambda m: f"[[{safe_naiad_title(subwiki, m.group(1)) or m.group(1)}]]", text)
        # Normalize excessive blank lines (e.g. Wikidot ACS headers)
        text = re.sub(r"[ \t]+\n", "\n", text)
        text = re.sub(r"\n{3,}", "\n\n", text).strip()
        nt = safe_naiad_title(subwiki, title)
        if not nt:
            continue
        src_u = r.get("url") or f"{spec['base_url']}/{urllib.parse.quote(title)}"
        tags_list = [spec.get("dialect", "dataset")]
        if isinstance(r.get("tags"), list):
            tags_list.extend(_clean_tag_name(str(t)) for t in r["tags"][:20] if _clean_tag_name(str(t)))
        fm_lines = []
        if r.get("url") or spec.get("_full_frontmatter"):
            fm_lines.append(f"source: {src_u}")
        if spec.get("_full_frontmatter"):
            fm_lines.append(f"license: {spec['license']}")
        fm_lines.append(f"tags: [{', '.join(dict.fromkeys(tags_list))}]")
        md = _render_slim_fm(fm_lines) + f"# {title}\n\n{text}\n"
        stats["max_page_bytes"] = max(stats["max_page_bytes"], len(md.encode("utf-8")))
        out_p = md_root / (nt + ".md")
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(md, encoding="utf-8")
        stats["mainspace_written"] += 1

    t_conv = time.perf_counter() - t_conv0
    return {
        "slug": subwiki, "name": spec["name"], "archetype": spec["archetype"],
        "format": spec["format"], "license": spec["license"], "archive_url": spec["url"],
        "download_bytes": dl_bytes, "download_s": round(t_dl, 3),
        "extract_s": round(t_extract, 3), "convert_s": round(t_conv, 3),
        "stats": stats,
    }


def import_git_markdown(spec: dict, work_dir: Path, md_root: Path) -> dict:
    subwiki = spec["slug"]
    repo_dir = work_dir / "git" / subwiki
    t0 = time.perf_counter()
    if not repo_dir.exists():
        repo_dir.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "clone", "--depth=1", spec["url"], str(repo_dir)], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    t_dl = time.perf_counter() - t0
    scan_root = repo_dir / spec["subdir"] if spec.get("subdir") else repo_dir
    dl_bytes = sum(p.stat().st_size for p in scan_root.rglob("*") if p.is_file() and ".git" not in p.parts)

    t_conv0 = time.perf_counter()
    stats = {"total_md_files": 0, "mainspace_written": 0, "max_page_bytes": 0}
    max_pages = spec.get("max_pages", 2000)
    md_files = [p for p in scan_root.rglob("*.md") if ".git" not in p.parts]
    for fp in sorted(md_files):
        stats["total_md_files"] += 1
        if stats["mainspace_written"] >= max_pages:
            continue
        rel = fp.relative_to(scan_root).as_posix()[:-3]
        nt = safe_naiad_title(subwiki, rel)
        if not nt:
            continue
        raw = fp.read_text(encoding="utf-8", errors="replace")
        # Strip existing frontmatter if present and prepend uniform Naiad provenance
        if raw.startswith("---\n") and "\n---\n" in raw[4:]:
            raw = raw.split("\n---\n", 1)[1]
        tags_list = ["git-wiki"]
        if "/" in rel:
            grp = _clean_tag_name(rel.split("/", 1)[0])
            if grp:
                tags_list.append(grp)
        src_rel = fp.relative_to(repo_dir).as_posix()
        fm_lines = []
        if spec.get("_full_frontmatter"):
            fm_lines.append(f"source: {spec['base_url']}/{src_rel}")
            fm_lines.append(f"license: {spec['license']}")
        fm_lines.append(f"tags: [{', '.join(dict.fromkeys(tags_list))}]")
        md = _render_slim_fm(fm_lines) + f"{raw.strip()}\n"
        stats["max_page_bytes"] = max(stats["max_page_bytes"], len(md.encode("utf-8")))
        out_p = md_root / (nt + ".md")
        out_p.parent.mkdir(parents=True, exist_ok=True)
        out_p.write_text(md, encoding="utf-8")
        stats["mainspace_written"] += 1

    t_conv = time.perf_counter() - t_conv0
    return {
        "slug": subwiki, "name": spec["name"], "archetype": spec["archetype"],
        "format": spec["format"], "license": spec["license"], "archive_url": spec["url"],
        "download_bytes": dl_bytes, "download_s": round(t_dl, 3),
        "extract_s": 0.0, "convert_s": round(t_conv, 3),
        "stats": stats,
    }


def benchmark_naiad_site(naiad_bin: Path, db_path: Path, sample_titles: list[str], search_terms: list[str]) -> dict:
    """Measure SQLite dbstat breakdown and live HTTP latencies against a real running `naiad serve`."""
    conn = sqlite3.connect(str(db_path))
    pages_total = conn.execute("SELECT COUNT(*) FROM pages WHERE deleted=0").fetchone()[0]
    names_total = conn.execute("SELECT COUNT(*) FROM names").fetchone()[0]
    links_total = conn.execute("SELECT COUNT(*) FROM links").fetchone()[0]
    tags_total = conn.execute("SELECT COUNT(*) FROM tags").fetchone()[0]
    redlinks_total = conn.execute(
        "SELECT COUNT(*) FROM names n WHERE NOT EXISTS(SELECT 1 FROM pages p WHERE p.name=n.id AND p.deleted=0)"
    ).fetchone()[0]
    dbstat = {}
    for tbl, sz in conn.execute("SELECT name, sum(pgsize) FROM dbstat GROUP BY name ORDER BY sum(pgsize) DESC").fetchall():
        dbstat[tbl] = sz
    conn.close()

    # Launch real `naiad serve` on an ephemeral localhost port for HTTP latency benchmarks
    port = 18743
    proc = subprocess.Popen(
        [str(naiad_bin), "-db", str(db_path), "-addr", f"127.0.0.1:{port}", "-name", "Living Wiki Pilot", "serve"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    lat_page, lat_raw, lat_brief, lat_search = [], [], [], []
    http_404 = 0
    http_errors = 0
    http_error_samples: list[str] = []
    try:
        # Wait until server binds
        for _ in range(40):
            try:
                urllib.request.urlopen(f"http://127.0.0.1:{port}/", timeout=1).read()
                break
            except Exception:
                time.sleep(0.1)

        def measure_get(path: str, bucket: list):
            nonlocal http_404, http_errors
            t0 = time.perf_counter()
            try:
                with urllib.request.urlopen(f"http://127.0.0.1:{port}{path}", timeout=5) as r:
                    _ = r.read()
                bucket.append((time.perf_counter() - t0) * 1000.0)
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    http_404 += 1
                else:
                    http_errors += 1
                if len(http_error_samples) < 10:
                    http_error_samples.append(f"{e.code} {path}")
            except Exception as e:
                http_errors += 1
                if len(http_error_samples) < 10:
                    http_error_samples.append(f"ERR {path}: {e}")

        for t in sample_titles[:60]:
            qt = urllib.parse.quote(t, safe="/")
            measure_get(f"/w/{qt}", lat_page)
            measure_get(f"/w/{qt}?raw", lat_raw)
            measure_get(f"/w/{qt}?brief", lat_brief)
        for q in search_terms:
            measure_get(f"/s/search?q={urllib.parse.quote(q)}", lat_search)
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=3)
        except Exception:
            proc.kill()

    def pct(arr, p):
        if not arr:
            return None
        s = sorted(arr)
        return round(s[min(len(s) - 1, int(len(s) * p))], 2)

    return {
        "db_bytes": db_path.stat().st_size,
        "pages": pages_total,
        "names": names_total,
        "links": links_total,
        "tags": tags_total,
        "redlink_names": redlinks_total,
        "bytes_per_page": round(db_path.stat().st_size / max(pages_total, 1), 1),
        "dbstat_bytes": dbstat,
        "http_404_count": http_404,
        "http_errors": http_errors,
        "http_error_samples": http_error_samples,
        "http_latency_ms": {
            "page_html_p50": pct(lat_page, 0.5), "page_html_p95": pct(lat_page, 0.95),
            "page_raw_p50": pct(lat_raw, 0.5),   "page_raw_p95": pct(lat_raw, 0.95),
            "page_brief_p50": pct(lat_brief, 0.5), "page_brief_p95": pct(lat_brief, 0.95),
            "search_p50": pct(lat_search, 0.5),  "search_p95": pct(lat_search, 0.95),
        },
    }


PARQUET_SCHEMA = pa.schema([
    ("wiki_id", pa.string()),
    ("subwiki", pa.string()),
    ("title", pa.string()),
    ("markdown", pa.large_string()),
    ("license", pa.string()),
    ("language", pa.string()),
    ("archetype", pa.string()),
    ("source_url", pa.string()),
    ("source_rev", pa.string()),
    ("source_date", pa.string()),
    ("tags", pa.list_(pa.string())),
    ("quality", pa.list_(pa.string())),
    ("bytes", pa.int32()),
])


def _parse_fm_quick(md: str) -> dict:
    fm: dict = {"tags": [], "quality": []}
    if not md.startswith("---\n"):
        return fm
    end = md.find("\n---\n", 4)
    if end == -1:
        return fm
    cur_list = None
    for line in md[4:end].splitlines():
        if line.startswith("  - ") and cur_list:
            fm[cur_list].append(line[4:].strip())
        else:
            cur_list = None
            if ":" in line:
                k, v = line.split(":", 1)
                k, v = k.strip(), v.strip()
                if not v and k in ("tags", "quality"):
                    cur_list = k
                elif v.startswith("[") and v.endswith("]"):
                    fm[k] = [x.strip() for x in v[1:-1].split(",") if x.strip()]
                else:
                    fm[k] = v
    return fm


FORMAT_SUFFIX_RE = re.compile(
    r"(?:-(?:zim|dw|git|xml|ia|hf|parquet|dokuwiki|mediawiki|kiwix|dump))+$",
    re.I,
)

# Multilingual wiki families mapped to single-level `<family>-<lang>` slugs for clean lexical sorting
# while preserving single-level Naiad subwiki scoping (so bare `[[Hola]]` maps inside `wikipedia-es/`).
_WMF_DOMAIN_FAMILIES = {
    "wikipedia.org": "wikipedia",
    "wiktionary.org": "wiktionary",
    "wikibooks.org": "wikibooks",
    "wikiquote.org": "wikiquote",
    "wikisource.org": "wikisource",
    "wikinews.org": "wikinews",
    "wikiversity.org": "wikiversity",
    "wikivoyage.org": "wikivoyage",
    "vikidia.org": "vikidia",
}
_WMF_SLUG_RE = re.compile(
    r"^([a-z]{2,3}(?:_[a-z]{2,4})?)(wikivoyage|wikibooks|wiktionary|wikiversity|wikiquote|wikisource|wikinews)$",
    re.I,
)


def canonical_subwiki_slug(slug: str, wiki_id: str = "", language: str = "") -> str:
    """Return canonical single-level subwiki slug:
    1. Strip ingestion-format suffixes (`-zim`, `-dw`, `-git`, etc.).
    2. Normalize language editions of multilingual families to `FAMILY-LANG`
       (e.g. `eswiki` -> `wikipedia-es`, `dewikivoyage` -> `wikivoyage-de`, `archlinuxcn` -> `archlinux-zh`).
    """
    clean = FORMAT_SUFFIX_RE.sub("", (slug or "").strip()).strip("-_")
    clean = clean or (slug or "").strip()
    low = clean.lower()
    wid = (wiki_id or "").strip().lower()

    # Special known multilingual aliases
    if low == "archlinuxcn" or wid == "wiki.archlinuxcn.org":
        return "archlinux-zh"

    # Domain-driven FAMILY-LANG detection (authoritative when wiki_id is known)
    if wid and "." in wid:
        sub, dom = wid.split(".", 1)
        fam = _WMF_DOMAIN_FAMILIES.get(dom)
        if fam and sub not in ("www", "meta", "commons", "incubator", "species", "mediawiki"):
            lang_part = sub.replace("_", "-")
            return f"{fam}-{lang_part}"

    # Fallback slug-driven detection for Wikimedia sister projects (`eswikivoyage` -> `wikivoyage-es`)
    m_sis = _WMF_SLUG_RE.match(low)
    if m_sis:
        return f"{m_sis.group(2)}-{m_sis.group(1).replace('_', '-')}"

    # Explicit `<lang>wiki` only when matching the declared ISO language code (never touches `muenchenwiki`, etc.)
    if language and low == f"{language.lower().replace('-', '_')}wiki":
        return f"wikipedia-{language.lower()}"

    return clean


def _is_redirect_md(md: str) -> bool:
    head = md[:400].lower()
    return "tags: [redirect]" in head or "redirect to [[" in head


def _merge_parquet_rows(existing_p: Path, new_buf: dict[str, list]) -> pa.Table:
    """Combine multiple archive sources for the same subwiki (preferring substantive, newer, richer pages)."""
    old_tbl = pq.read_table(str(existing_p))
    cols = [f.name for f in PARQUET_SCHEMA]
    merged: dict[str, tuple[tuple[int, str, int], list]] = {}

    def _ingest_dict(d: dict[str, list], n: int):
        for i in range(n):
            title = d["title"][i]
            key = title.casefold()
            md = d["markdown"][i]
            rank = (0 if _is_redirect_md(md) else 1, str(d["source_date"][i] or ""), int(d["bytes"][i] or 0))
            prev = merged.get(key)
            if prev is None or rank > prev[0]:
                merged[key] = (rank, [d[c][i] for c in cols])

    old_d = old_tbl.to_pydict()
    _ingest_dict(old_d, old_tbl.num_rows)
    _ingest_dict(new_buf, len(new_buf["title"]))

    out_buf: dict[str, list] = {c: [] for c in cols}
    for key in sorted(merged.keys()):
        row = merged[key][1]
        for idx, c in enumerate(cols):
            out_buf[c].append(row[idx])
    return pa.table(out_buf, schema=PARQUET_SCHEMA)


def write_wiki_parquet(
    wiki_md: Path, spec: dict, parquet_dir: Path, row_group_size: int = 10_000, merge_existing: bool = False
) -> tuple[Path, int, int]:
    """Atomically write all converted FORMAT.md pages for one wiki to `<parquet_dir>/<slug>.parquet`."""
    parquet_dir.mkdir(parents=True, exist_ok=True)
    wiki_id = spec.get("wiki_id") or urllib.parse.urlparse(spec["base_url"]).netloc or spec["slug"]
    lang = spec.get("language", "")
    slug = canonical_subwiki_slug(spec["slug"], wiki_id=wiki_id, language=lang)
    final_p = parquet_dir / f"{slug}.parquet"
    tmp_p = parquet_dir / f".{slug}.parquet.tmp"
    if tmp_p.exists():
        tmp_p.unlink()

    arch = spec.get("archetype", "")
    default_lic = spec.get("license", "")
    buf: dict[str, list] = {f.name: [] for f in PARQUET_SCHEMA}
    total_rows = 0

    def _collect_all() -> dict[str, list]:
        all_buf: dict[str, list] = {f.name: [] for f in PARQUET_SCHEMA}
        for fp in sorted(wiki_md.rglob("*.md")):
            rel = fp.relative_to(wiki_md).as_posix()[:-3]
            if rel.startswith("t/"):
                title = "t:" + rel[2:]
            elif rel.startswith("d/"):
                title = "d:" + rel[2:]
            else:
                title = rel
            md = fp.read_text(encoding="utf-8", errors="replace")
            fm = _parse_fm_quick(md)
            all_buf["wiki_id"].append(wiki_id)
            all_buf["subwiki"].append(slug)
            all_buf["title"].append(title)
            all_buf["markdown"].append(md)
            all_buf["license"].append(str(fm.get("license") or default_lic))
            all_buf["language"].append(lang)
            all_buf["archetype"].append(arch)
            all_buf["source_url"].append(str(fm.get("source") or _derive_source_url(spec, title)))
            all_buf["source_rev"].append(str(fm.get("source_rev") or ""))
            all_buf["source_date"].append(str(fm.get("source_date") or ""))
            all_buf["tags"].append(fm.get("tags") if isinstance(fm.get("tags"), list) else [])
            all_buf["quality"].append(fm.get("quality") if isinstance(fm.get("quality"), list) else [])
            all_buf["bytes"].append(len(md.encode("utf-8")))
        return all_buf

    if merge_existing and final_p.exists():
        merged_tbl = _merge_parquet_rows(final_p, _collect_all())
        pq.write_table(merged_tbl, str(tmp_p), compression="zstd", compression_level=6, row_group_size=row_group_size)
        tmp_p.rename(final_p)
        return final_p, merged_tbl.num_rows, final_p.stat().st_size

    writer = pq.ParquetWriter(str(tmp_p), PARQUET_SCHEMA, compression="zstd", compression_level=6)
    try:
        def _flush():
            nonlocal total_rows, buf
            n = len(buf["title"])
            if n == 0:
                return
            writer.write_table(pa.table(buf, schema=PARQUET_SCHEMA))
            total_rows += n
            buf = {f.name: [] for f in PARQUET_SCHEMA}

        for fp in sorted(wiki_md.rglob("*.md")):
            rel = fp.relative_to(wiki_md).as_posix()[:-3]
            if rel.startswith("t/"):
                title = "t:" + rel[2:]
            elif rel.startswith("d/"):
                title = "d:" + rel[2:]
            else:
                title = rel
            md = fp.read_text(encoding="utf-8", errors="replace")
            fm = _parse_fm_quick(md)
            buf["wiki_id"].append(wiki_id)
            buf["subwiki"].append(slug)
            buf["title"].append(title)
            buf["markdown"].append(md)
            buf["license"].append(str(fm.get("license") or default_lic))
            buf["language"].append(lang)
            buf["archetype"].append(arch)
            buf["source_url"].append(str(fm.get("source") or _derive_source_url(spec, title)))
            buf["source_rev"].append(str(fm.get("source_rev") or ""))
            buf["source_date"].append(str(fm.get("source_date") or ""))
            buf["tags"].append(fm.get("tags") if isinstance(fm.get("tags"), list) else [])
            buf["quality"].append(fm.get("quality") if isinstance(fm.get("quality"), list) else [])
            buf["bytes"].append(len(md.encode("utf-8")))
            if len(buf["title"]) >= row_group_size:
                _flush()
        _flush()
    finally:
        writer.close()

    tmp_p.rename(final_p)
    return final_p, total_rows, final_p.stat().st_size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--manifest", required=True, help="JSON manifest of archived wikis to import")
    ap.add_argument("--naiad-bin", required=True, help="Path to compiled naiad binary")
    ap.add_argument("--work-dir", required=True, help="Working directory for downloads, MD staging, and SQLite DB")
    ap.add_argument("--report-out", required=True, help="Path to write JSON benchmark report")
    ap.add_argument("--workers", type=int, default=max(1, os.cpu_count() or 1), help="Parallel converter worker processes")
    ap.add_argument("--parquet-dir", default="", help="Optional output directory for atomic per-wiki Zstd-6 Parquet files")
    ap.add_argument("--cleanup-staging", action="store_true", help="Delete per-wiki downloads/extracted/md_stage right after import+Parquet")
    ap.add_argument("--cache-dir", default="", help="Optional existing downloads directory to symlink/reuse cached archives")
    ap.add_argument("--zst-db-out", default="", help="Optional output path for Zstd-6 compressed final SQLite DB (.db.zst)")
    ap.add_argument("--resume", action="store_true", help="Keep existing DB/report/Parquet files and skip already-completed wikis")
    ap.add_argument("--slice", default="", help="Optional START:END index slice of manifest to process in this wave")
    ap.add_argument("--skip-benchmark", action="store_true", help="Skip live HTTP benchmark & .db.zst compression (for intermediate waves)")
    ap.add_argument("--full-frontmatter", action="store_true", help="Emit verbose per-page source/license frontmatter instead of slim frontmatter")
    args = ap.parse_args()

    manifest = json.loads(Path(args.manifest).read_text(encoding="utf-8"))
    work_dir = Path(args.work_dir)
    md_root = work_dir / "md_stage"
    db_path = work_dir / "pilot_naiad.db"
    naiad_bin = Path(args.naiad_bin)
    cache_dir = Path(args.cache_dir) if args.cache_dir else None
    pq_dir = Path(args.parquet_dir) if args.parquet_dir else None
    report_p = Path(args.report_out)

    # Normalize every subwiki slug to canonical single-level FAMILY-LANG format-free identity;
    # combine matching wiki_ids or flag conflicts for manual review.
    seen_slug_wid: dict[str, str] = {}
    manual_review_conflicts: list[dict] = []
    cleaned_manifest: list[dict] = []
    for raw_spec in manifest:
        s = dict(raw_spec)
        s["_full_frontmatter"] = bool(args.full_frontmatter)
        orig_slug = s["slug"]
        wid = (s.get("wiki_id") or urllib.parse.urlparse(s.get("base_url", "")).netloc or orig_slug).lower()
        slug = canonical_subwiki_slug(orig_slug, wiki_id=wid, language=s.get("language", ""))
        s["slug"] = slug
        if slug in seen_slug_wid:
            if seen_slug_wid[slug] == wid:
                s["_merge_existing"] = True
                print(f"  [merge] combining additional source for subwiki '{slug}' ({wid})", flush=True)
            else:
                conflict = {
                    "slug": slug,
                    "existing_wiki_id": seen_slug_wid[slug],
                    "conflicting_wiki_id": wid,
                    "conflicting_name": s.get("name", ""),
                    "conflicting_url": s.get("url", ""),
                    "action": "flagged_for_manual_review",
                }
                manual_review_conflicts.append(conflict)
                print(f"  [REVIEW CONFLICT] subwiki '{slug}' matches two distinct wiki_ids ({seen_slug_wid[slug]} vs {wid}) — flagged for manual review", flush=True)
                continue
        else:
            seen_slug_wid[slug] = wid
        cleaned_manifest.append(s)
    manifest = cleaned_manifest
    if manual_review_conflicts:
        conflict_p = work_dir / "manual_review_conflicts.json"
        work_dir.mkdir(parents=True, exist_ok=True)
        conflict_p.write_text(json.dumps(manual_review_conflicts, indent=2, ensure_ascii=False), encoding="utf-8")

    prev_by_slug: dict[str, dict] = {}
    if args.resume:
        if report_p.exists():
            try:
                old_rep = json.loads(report_p.read_text(encoding="utf-8"))
                for w in old_rep.get("pilot_wikis", []):
                    if not w.get("error") and w.get("naiad_exit_code", 0) == 0 and w.get("naiad_stdout"):
                        prev_by_slug[canonical_subwiki_slug(w["slug"])] = w
            except Exception:
                pass
    else:
        if md_root.exists():
            shutil.rmtree(md_root)
        for p_rm in (db_path, Path(str(db_path) + "-wal"), Path(str(db_path) + "-shm")):
            if p_rm.exists():
                p_rm.unlink()
        if pq_dir and pq_dir.exists():
            for old in pq_dir.glob("*.parquet"):
                old.unlink()

    md_root.mkdir(parents=True, exist_ok=True)
    (work_dir / "downloads").mkdir(parents=True, exist_ok=True)
    if pq_dir:
        pq_dir.mkdir(parents=True, exist_ok=True)

    # Determine wave slice
    if args.slice:
        s_lo, s_hi = args.slice.split(":", 1)
        lo = int(s_lo) if s_lo else 0
        hi = int(s_hi) if s_hi else len(manifest)
        wave_slugs = {manifest[i]["slug"] for i in range(max(0, lo), min(len(manifest), hi))}
    else:
        wave_slugs = {s["slug"] for s in manifest}

    importers = {
        "mediawiki_xml": import_mediawiki_xml,
        "dokuwiki_ia": import_dokuwiki_ia,
        "kiwix_zim": import_kiwix_zim,
        "hf_parquet": import_hf_parquet,
        "git_markdown": import_git_markdown,
    }

    per_wiki_results = []
    for spec in manifest:
        slug = spec["slug"]
        if args.resume and slug in prev_by_slug and not spec.get("_merge_existing"):
            if not pq_dir or (pq_dir / f"{slug}.parquet").exists():
                per_wiki_results.append(prev_by_slug[slug])
                continue
        if slug not in wave_slugs:
            if slug in prev_by_slug:
                per_wiki_results.append(prev_by_slug[slug])
            continue

        spec = dict(spec)
        spec["_workers"] = args.workers
        print(f"\n==> [{slug}] ({spec['archetype']}, {spec['format']}, workers={args.workers})", flush=True)
        wiki_md = md_root / "_per_wiki" / slug
        if wiki_md.exists():
            shutil.rmtree(wiki_md)
        wiki_md.mkdir(parents=True, exist_ok=True)

        if cache_dir and spec.get("filename"):
            cached = cache_dir / spec["filename"]
            target_dl = work_dir / "downloads" / spec["filename"]
            if cached.exists() and cached.stat().st_size > 0 and not target_dl.exists():
                target_dl.symlink_to(cached.resolve())

        try:
            res = importers[spec["format"]](spec, work_dir, wiki_md)
            t_imp0 = time.perf_counter()
            proc = subprocess.run(
                [str(naiad_bin), "-db", str(db_path), "import", str(wiki_md)],
                capture_output=True, text=True,
            )
            t_imp = time.perf_counter() - t_imp0
            if proc.returncode != 0:
                raise RuntimeError(f"naiad import failed (rc={proc.returncode}): {proc.stderr.strip()}")
            res["language"] = spec.get("language", "")
            res["naiad_import_s"] = round(t_imp, 3)
            res["total_s"] = round(res["download_s"] + res["extract_s"] + res["convert_s"] + t_imp, 3)
            res["naiad_exit_code"] = proc.returncode
            res["naiad_stdout"] = proc.stdout.strip()
            left_out = [l for l in proc.stderr.splitlines() if l.startswith("left out ")]
            res["naiad_left_out_count"] = len(left_out)
            res["naiad_left_out_samples"] = left_out[:5]

            # Write structured source page `d/source/<slug>.md` -> `d:source/<slug>` per FORMAT.md ccad675
            src_root = md_root / "_sources"
            if src_root.exists():
                shutil.rmtree(src_root)
            src_dir = src_root / "d" / "source"
            src_dir.mkdir(parents=True, exist_ok=True)
            (src_dir / f"{slug}.md").write_text(
                f"---\nwork: \"{slug}\"\nsource: {spec['base_url']}\nlicense: {spec['license']}\n"
                f"language: {spec.get('language', '')}\n"
                f"article: {spec['base_url'].rstrip('/')}/wiki/{{}}\ntags: [pilot, {spec['archetype']}]\n---\n"
                f"# {spec['name']}\n\nImported from archived dump: {spec['url']}\n",
                encoding="utf-8",
            )
            subprocess.run([str(naiad_bin), "-db", str(db_path), "import", str(src_root)], capture_output=True)

            pq_msg = ""
            if pq_dir is not None:
                pq_path, pq_rows, pq_bytes = write_wiki_parquet(
                    wiki_md, spec, pq_dir, merge_existing=bool(spec.get("_merge_existing"))
                )
                res["parquet_file"] = pq_path.name
                res["parquet_rows"] = pq_rows
                res["parquet_bytes"] = pq_bytes
                pq_msg = f", pq={pq_rows:,} rows/{pq_bytes/1e6:.2f}MB"

            print(
                f"    dl={res['download_s']:.2f}s ({res['download_bytes']/1e6:.2f}MB) "
                f"ext={res['extract_s']:.2f}s conv={res['convert_s']:.2f}s "
                f"naiad_import={res['naiad_import_s']:.2f}s -> {res['naiad_stdout']} "
                f"(left_out={len(left_out)}{pq_msg})",
                flush=True,
            )
            per_wiki_results.append(res)
            # Save incremental checkpoint report after every wiki
            report_p.write_text(json.dumps({
                "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                "workers": args.workers,
                "pilot_wikis": per_wiki_results,
            }, indent=2), encoding="utf-8")
        except Exception as e:
            print(f"    ERROR importing {slug}: {e}", flush=True)
            per_wiki_results.append({"slug": slug, "name": spec["name"], "error": str(e)})
        finally:
            if args.cleanup_staging:
                shutil.rmtree(wiki_md, ignore_errors=True)
                shutil.rmtree(work_dir / "extracted" / slug, ignore_errors=True)
                if spec.get("filename"):
                    dl_p = work_dir / "downloads" / spec["filename"]
                    if dl_p.is_symlink() or dl_p.exists():
                        dl_p.unlink(missing_ok=True)
                    ex_7z = work_dir / "downloads" / (Path(spec["filename"]).stem + "_extracted")
                    if ex_7z.exists():
                        shutil.rmtree(ex_7z, ignore_errors=True)
                git_d = work_dir / "git" / slug
                if git_d.exists():
                    shutil.rmtree(git_d, ignore_errors=True)

    pq_summary = None
    if pq_dir is not None:
        shards_info = [
            {"file": p.name, "bytes": p.stat().st_size, "rows": pq.read_metadata(str(p)).num_rows}
            for p in sorted(pq_dir.glob("*.parquet"))
        ]
        pq_summary = {
            "total_rows": sum(s["rows"] for s in shards_info),
            "total_bytes": sum(s["bytes"] for s in shards_info),
            "shards": shards_info,
        }
        print(f"\n==> Parquet status: {pq_summary['total_rows']:,} rows across {len(shards_info)} file(s), {pq_summary['total_bytes']/1e6:.2f} MB total", flush=True)

    if args.skip_benchmark:
        report_p.write_text(json.dumps({
            "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "workers": args.workers,
            "pilot_wikis": per_wiki_results,
            "parquet_export": pq_summary,
        }, indent=2), encoding="utf-8")
        print(f"Wave checkpoint saved to {report_p}", flush=True)
        return

    # Sample up to 2 titles per imported subwiki for live HTTP benchmark (up to 60 pages)
    conn = sqlite3.connect(str(db_path))
    sample_titles = []
    per_wiki_sample = max(2, 40 // max(len(manifest), 1))
    for spec in manifest:
        rows = conn.execute(
            "SELECT title FROM pages WHERE title LIKE ? AND deleted=0 ORDER BY id LIMIT ?",
            (f"{spec['slug']}/%", per_wiki_sample),
        ).fetchall()
        sample_titles.extend(r[0] for r in rows)
    conn.close()

    print(f"\n==> Benchmarking live Naiad server ({len(sample_titles)} sampled pages + 10 FTS5 queries)...", flush=True)
    bench = benchmark_naiad_site(
        naiad_bin, db_path, sample_titles,
        ["history", "wiki", "world", "linux", "language", "system", "water", "city", "music", "science"],
    )
    print(json.dumps(bench, indent=2), flush=True)

    zst_info = None
    if args.zst_db_out:
        c_chk = sqlite3.connect(str(db_path))
        c_chk.execute("PRAGMA wal_checkpoint(TRUNCATE)")
        c_chk.close()
        zst_out = Path(args.zst_db_out)
        zst_out.parent.mkdir(parents=True, exist_ok=True)
        t_z0 = time.perf_counter()
        cctx = zstd.ZstdCompressor(level=6, threads=args.workers)
        with open(db_path, "rb") as fin, open(zst_out, "wb") as fout:
            cctx.copy_stream(fin, fout)
        t_z = time.perf_counter() - t_z0
        zst_info = {"file": str(zst_out), "bytes": zst_out.stat().st_size, "compress_s": round(t_z, 2)}
        print(f"==> Compressed Naiad DB -> {zst_out} ({zst_info['bytes']/1e6:.2f} MB in {t_z:.2f}s)", flush=True)

    report = {
        "generated_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
        "workers": args.workers,
        "pilot_wikis": per_wiki_results,
        "parquet_export": pq_summary,
        "naiad_db_zst": zst_info,
        "naiad_benchmark": bench,
    }
    report_p.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nFull pilot benchmark saved to {report_p}", flush=True)


if __name__ == "__main__":
    main()

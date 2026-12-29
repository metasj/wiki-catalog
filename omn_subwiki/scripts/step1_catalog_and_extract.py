#!/usr/bin/env python3
"""Step 1 & Step 3 ingestion: Catalog 12 AI, ML, and NLP wikis / reference works,
fetch their real live article/section indices with exact source URLs, and emit:
- raw/catalog_metadata.json
- raw/catalog_indices.json
- vault/d/omn-wiki-catalog.md (Naiad /d/ dataset page)
- vault/d/source/omn-<id>.md (Naiad source pages)
- vault/omn/wiki-catalog.md (subwiki catalog overview page)
"""

import html
import json
import re
import time
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path("/home/antigravity/metasj/wiki-catalog/omn_subwiki")
RAW = ROOT / "raw"
VAULT = ROOT / "vault"
UA = "naiad-omn-builder/0.1 (research wiki cataloger; polite single fetch)"


def fetch_text(url: str, timeout: int = 10) -> str:
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", errors="replace")


def fetch_json(url: str, timeout: int = 10):
    return json.loads(fetch_text(url, timeout=timeout))


def clean_title(t: str) -> str:
    t = html.unescape(re.sub(r"<[^>]+>", "", t))
    t = re.sub(r"\s+", " ", t).strip()
    t = t.strip(":;—–-•*# ")
    return t


CATALOG = [
    {
        "id": "wikipedia-ai",
        "name": "Wikipedia: AI, ML & NLP Glossaries and Outlines",
        "url": "https://en.wikipedia.org/wiki/Glossary_of_artificial_intelligence",
        "kind": "encyclopedia-wiki",
        "license": "CC-BY-SA-4.0",
        "scope": "AI, ML, NLP",
        "description": "English Wikipedia's Glossary of Artificial Intelligence plus Outlines of Machine Learning and Natural Language Processing, linking to canonical encyclopedic articles.",
    },
    {
        "id": "scholarpedia-ml",
        "name": "Scholarpedia: Computational Intelligence & Machine Learning",
        "url": "http://www.scholarpedia.org/article/Encyclopedia:Computational_intelligence",
        "kind": "peer-reviewed-wiki",
        "license": "CC-BY-NC-SA-3.0",
        "scope": "ML, Neural Networks, Computational Intelligence",
        "description": "Peer-reviewed open-access encyclopedia written by invited researchers (e.g., Bengio, Schmidhuber, Hinton, Sutton) covering neural networks, RL, and statistical learning.",
    },
    {
        "id": "google-ml-glossary",
        "name": "Google Machine Learning & Generative AI Glossary",
        "url": "https://developers.google.com/machine-learning/glossary",
        "kind": "reference-glossary",
        "license": "CC-BY-4.0",
        "scope": "ML, Deep Learning, LLMs",
        "description": "Maintained reference glossary of 700+ machine learning, deep learning, fairness, and generative AI / LLM definitions.",
    },
    {
        "id": "ml-glossary",
        "name": "ML Glossary (ml-cheatsheet)",
        "url": "https://ml-cheatsheet.readthedocs.io/en/latest/",
        "kind": "open-wiki-docs",
        "license": "MIT",
        "scope": "Core ML, Neural Networks, Math",
        "description": "Open-source Sphinx/GitHub reference wiki covering activation functions, loss functions, backpropagation, optimizers, architectures, and core ML concepts.",
    },
    {
        "id": "hf-llm-course",
        "name": "Hugging Face LLM & NLP Course",
        "url": "https://huggingface.co/learn/llm-course",
        "kind": "open-course-wiki",
        "license": "Apache-2.0",
        "scope": "NLP, Transformers, LLMs",
        "description": "Open-source modular course and conceptual reference on Transformer models, tokenizers, fine-tuning, datasets, alignment/post-training, and applied NLP tasks.",
    },
    {
        "id": "d2l",
        "name": "Dive into Deep Learning (D2L.ai)",
        "url": "https://d2l.ai/",
        "kind": "open-textbook",
        "license": "CC-BY-SA-4.0",
        "scope": "Deep Learning, NLP, Attention, Optimization",
        "description": "Interactive open-source textbook covering linear models, CNNs, RNNs, attention & Transformers, optimization, pretraining, and NLP applications.",
    },
    {
        "id": "jurafsky-martin-slp3",
        "name": "Speech and Language Processing, 3rd ed. (Jurafsky & Martin)",
        "url": "https://web.stanford.edu/~jurafsky/slp3/",
        "kind": "reference-textbook",
        "license": "Free-online-draft",
        "scope": "NLP, Speech, LLMs",
        "description": "Standard computational linguistics and NLP textbook (continuously updated through 2026) spanning n-grams, embeddings, Transformers, post-training, parsing, semantics, and speech.",
    },
    {
        "id": "nlp-progress",
        "name": "NLP-Progress (Sebastian Ruder)",
        "url": "https://nlpprogress.com/",
        "kind": "task-taxonomy-wiki",
        "license": "MIT",
        "scope": "NLP Tasks & Benchmarks",
        "description": "Community-maintained GitHub wiki tracking canonical NLP tasks, datasets, evaluation metrics, and state-of-the-art progress across languages.",
    },
    {
        "id": "prompting-guide",
        "name": "Prompt Engineering Guide (DAIR.AI)",
        "url": "https://www.promptingguide.ai/",
        "kind": "open-wiki-guide",
        "license": "MIT",
        "scope": "LLMs, Prompting, Agents, RAG",
        "description": "Open community guide covering LLM prompting techniques, reasoning methods, retrieval-augmented generation, agents, context engineering, and safety risks.",
    },
    {
        "id": "pathmind-ai-wiki",
        "name": "Pathmind Artificial Intelligence Wiki",
        "url": "https://wiki.pathmind.com/",
        "kind": "topic-wiki",
        "license": "Web-reference",
        "scope": "AI, Deep Learning, RL",
        "description": "Conceptual AI and deep learning wiki explaining neural architectures, reinforcement learning, embeddings, optimization, and evaluation metrics.",
    },
    {
        "id": "neel-mech-interp",
        "name": "Mechanistic Interpretability Explainer & Glossary (Neel Nanda)",
        "url": "https://www.neelnanda.io/mechanistic-interpretability/glossary",
        "kind": "specialist-glossary",
        "license": "Web-reference",
        "scope": "Mechanistic Interpretability, Transformers",
        "description": "Canonical practitioner glossary of transformer circuits, superposition, sparse autoencoders, induction heads, activation patching, and residual stream mechanics.",
    },
    {
        "id": "aisafety-info",
        "name": "AISafety.info (Stampy AI Safety Wiki)",
        "url": "https://aisafety.info/",
        "kind": "qa-wiki",
        "license": "CC-BY-4.0",
        "scope": "AI Safety, Alignment, Governance",
        "description": "Collaborative Q&A wiki covering AI alignment, interpretability, RLHF, scalable oversight, mesa-optimization, governance, and frontier model risks.",
    },
]


def extract_wikipedia_ai():
    entries = []
    seen = set()
    # 1. Glossary of artificial intelligence (terms from <dt> / bold links in HTML)
    data = fetch_json(
        "https://en.wikipedia.org/w/api.php?action=parse&page=Glossary_of_artificial_intelligence&prop=text&format=json"
    )
    html_text = data["parse"]["text"]["*"]
    for m in re.finditer(r'<dt[^>]*class="glossary"[^>]*id="([^"]+)"[^>]*>(.*?)</dt>', html_text, re.S):
        anchor, inner = m.group(1), m.group(2)
        title = clean_title(inner)
        if not title or len(title) < 2:
            continue
        # If there's a direct article link inside <dt>, prefer it; else glossary anchor
        lm = re.search(r'href="/wiki/([^"#]+)"', inner)
        if lm and not lm.group(1).startswith(("File:", "Help:", "Special:")):
            url = "https://en.wikipedia.org/wiki/" + lm.group(1)
        else:
            url = "https://en.wikipedia.org/wiki/Glossary_of_artificial_intelligence#" + anchor
        key = title.lower()
        if key not in seen:
            seen.add(key)
            entries.append({"wiki_id": "wikipedia-ai", "title": title, "url": url, "kind": "glossary-term"})

    # 2. Outlines of Machine Learning and Natural Language Processing
    for page in ["Outline_of_machine_learning", "Outline_of_natural_language_processing"]:
        time.sleep(0.2)
        odata = fetch_json(
            f"https://en.wikipedia.org/w/api.php?action=parse&page={page}&prop=text&format=json"
        )
        ohtml = odata["parse"]["text"]["*"]
        # Extract list item leading links <li><a href="/wiki/..." title="...">
        for m in re.finditer(r'<li[^>]*>\s*(?:<b>)?<a href="/wiki/([^"#]+)"[^>]*>([^<]+)</a>', ohtml):
            slug, label = m.group(1), clean_title(m.group(2))
            if any(slug.startswith(p) for p in ("File:", "Help:", "Special:", "Category:", "Wikipedia:", "Portal:", "Template:")):
                continue
            if not label or len(label) < 2 or label.lower() in ("edit", "v", "t", "e"):
                continue
            key = label.lower()
            if key not in seen:
                seen.add(key)
                entries.append(
                    {
                        "wiki_id": "wikipedia-ai",
                        "title": label,
                        "url": "https://en.wikipedia.org/wiki/" + slug,
                        "kind": "outline-topic",
                    }
                )
    return entries


def extract_scholarpedia():
    entries = []
    seen = set()
    cats = [
        "Category:Machine_learning",
        "Category:Neural_networks",
        "Category:Computational_Intelligence",
        "Category:Artificial_Intelligence",
        "Category:Reinforcement_learning",
        "Category:Deep_learning",
    ]
    for cat in cats:
        try:
            data = fetch_json(
                f"http://www.scholarpedia.org/w/api.php?action=query&list=categorymembers&cmtitle={cat}&cmnamespace=0&cmlimit=500&format=json"
            )
            for item in data.get("query", {}).get("categorymembers", []):
                title = clean_title(item["title"])
                if not title or ":" in title:
                    continue
                key = title.lower()
                if key not in seen:
                    seen.add(key)
                    url = "http://www.scholarpedia.org/article/" + urllib.parse.quote(title.replace(" ", "_"))
                    entries.append({"wiki_id": "scholarpedia-ml", "title": title, "url": url, "kind": "article"})
            time.sleep(0.15)
        except Exception as e:
            print(f"  warn scholarpedia {cat}: {e}")
    # Also parse Encyclopedia:Computational_intelligence links
    try:
        edata = fetch_json(
            "http://www.scholarpedia.org/w/api.php?action=parse&page=Encyclopedia:Computational_intelligence&prop=links&format=json"
        )
        for lk in edata.get("parse", {}).get("links", []):
            if lk.get("ns") == 0 and "exists" in lk:
                title = clean_title(lk["*"])
                key = title.lower()
                if key not in seen and ":" not in title and len(title) > 2:
                    seen.add(key)
                    url = "http://www.scholarpedia.org/article/" + urllib.parse.quote(title.replace(" ", "_"))
                    entries.append({"wiki_id": "scholarpedia-ml", "title": title, "url": url, "kind": "article"})
    except Exception as e:
        print(f"  warn scholarpedia encyc: {e}")
    return entries


def extract_google_ml_glossary():
    html_text = fetch_text("https://developers.google.com/machine-learning/glossary")
    entries = []
    seen = set()
    for m in re.finditer(r'<h2[^>]*id="([^"]+)"[^>]*>(.*?)</h2>', html_text, re.S):
        anchor, inner = m.group(1), m.group(2)
        title = clean_title(inner)
        if not title or len(title) <= 1 or anchor in ("key-takeaways-panel-title", "abbreviations"):
            continue
        key = title.lower()
        if key not in seen:
            seen.add(key)
            entries.append(
                {
                    "wiki_id": "google-ml-glossary",
                    "title": title,
                    "url": f"https://developers.google.com/machine-learning/glossary#{anchor}",
                    "kind": "glossary-term",
                }
            )
    return entries


def extract_ml_glossary():
    tree = fetch_json("https://api.github.com/repos/bfortuner/ml-glossary/git/trees/master?recursive=1")["tree"]
    rst_files = sorted(
        x["path"] for x in tree if x["path"].startswith("docs/") and x["path"].endswith(".rst")
        and x["path"] not in ("docs/index.rst", "docs/contribute.rst", "docs/about.rst")
    )
    entries = []
    seen = set()
    for path in rst_files:
        raw_url = f"https://raw.githubusercontent.com/bfortuner/ml-glossary/master/{path}"
        doc_slug = Path(path).stem
        web_base = f"https://ml-cheatsheet.readthedocs.io/en/latest/{doc_slug}.html"
        txt = fetch_text(raw_url)
        lines = txt.splitlines()
        for i in range(len(lines) - 1):
            cur = lines[i].strip()
            nxt = lines[i + 1].strip()
            if cur and len(nxt) >= 3 and re.fullmatch(r"[=\-~^\"`]+", nxt):
                ch = nxt[0]
                if ch in ("=", "-", "~"):
                    # Clean RST inline markup
                    title = re.sub(r":\w+:`([^`]+)`", r"\1", cur)
                    title = re.sub(r"`([^`<]+)(?:<[^>]+>)?`_", r"\1", title)
                    title = clean_title(title)
                    if not title or title.lower() in ("contents", "references", "further reading", "code", "pros", "cons", "math", "summary", "overview", "introduction", "glossary"):
                        continue
                    anchor = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")
                    key = title.lower()
                    if key not in seen:
                        seen.add(key)
                        kind = "article" if ch == "=" else "section"
                        url = web_base if ch == "=" else f"{web_base}#{anchor}"
                        entries.append({"wiki_id": "ml-glossary", "title": title, "url": url, "kind": kind})
        time.sleep(0.05)
    return entries


def extract_hf_course():
    txt = fetch_text("https://raw.githubusercontent.com/huggingface/course/main/chapters/en/_toctree.yml")
    entries = []
    seen = set()
    # Parse simple YAML sections: local: ... / title: ...
    cur_local = None
    for line in txt.splitlines():
        lm = re.search(r"local:\s*(.+)", line)
        tm = re.search(r"title:\s*(.+)", line)
        if lm:
            cur_local = lm.group(1).strip().strip("\"'")
        elif tm:
            title = clean_title(tm.group(1).strip().strip("\"'"))
            if not title or title.lower().startswith(("end-of-chapter quiz", "quiz", "chapter ")):
                cur_local = None
                continue
            if cur_local:
                url = f"https://huggingface.co/learn/llm-course/{cur_local}"
            else:
                url = "https://huggingface.co/learn/llm-course"
            key = title.lower()
            if key not in seen:
                seen.add(key)
                entries.append({"wiki_id": "hf-llm-course", "title": title, "url": url, "kind": "section"})
            cur_local = None
    return entries


def extract_d2l():
    tree = fetch_json("https://api.github.com/repos/d2l-ai/d2l-en/git/trees/master?recursive=1")["tree"]
    md_files = sorted(
        x["path"]
        for x in tree
        if x["path"].startswith("chapter_") and x["path"].endswith(".md")
    )
    entries = []
    seen = set()
    for path in md_files:
        # Derive clean title from path and fetch first heading for key chapters (or fetch all? 170 small fetches or batch)
        # Fetching first 400 bytes via raw GitHub is super fast? Let's fetch raw md for all chapter_*/*.md (~150 files) cleanly?
        # Even better: check how many md_files there are; if <= 180, fetch with 4-thread pool or sequentially!
        pass
    import concurrent.futures

    def grab(path):
        raw_url = f"https://raw.githubusercontent.com/d2l-ai/d2l-en/master/{path}"
        req = urllib.request.Request(raw_url, headers={"User-Agent": UA, "Range": "bytes=0-600"})
        try:
            with urllib.request.urlopen(req, timeout=15) as r:
                head = r.read().decode("utf-8", errors="replace")
            m = re.search(r"^#\s+(.+)$", head, re.M)
            title = clean_title(m.group(1)) if m else path
            # Remove sphinx labels or numbers
            title = re.sub(r":numref:`[^`]+`", "", title).strip()
            web_path = path[:-3] + ".html"
            url = f"https://d2l.ai/{web_path}"
            kind = "chapter" if path.endswith("/index.md") else "section"
            return {"wiki_id": "d2l", "title": title, "url": url, "kind": kind}
        except Exception:
            return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(grab, md_files):
            if res and res["title"]:
                key = res["title"].lower()
                if key not in seen and key not in ("index", "summary", "exercises"):
                    seen.add(key)
                    entries.append(res)
    return entries


def extract_slp3():
    html_text = fetch_text("https://web.stanford.edu/~jurafsky/slp3/")
    entries = []
    seen = set()
    # Grab chapter PDF links and their text
    for m in re.finditer(r'href="([A-Za-z0-9_/-]+\.pdf)"[^>]*>(.*?)</a>', html_text, re.S):
        href, label = m.group(1), clean_title(m.group(2))
        if not label or label.lower() in ("pdf", "slides", "here is a single pdf of aug 19, 2026 book!") or "slides/" in href or "ed3book" in href or "old_" in href:
            continue
        if len(label) < 3:
            continue
        url = "https://web.stanford.edu/~jurafsky/slp3/" + href
        key = label.lower()
        if key not in seen:
            seen.add(key)
            entries.append({"wiki_id": "jurafsky-martin-slp3", "title": label, "url": url, "kind": "chapter"})
    # Also parse chapter subtopics listed next to links (text in <li> or <p> after chapter links)
    return entries


def extract_nlp_progress():
    tree = fetch_json("https://api.github.com/repos/sebastianruder/NLP-progress/git/trees/master?recursive=1")["tree"]
    md_files = sorted(
        x["path"] for x in tree if x["path"].startswith("english/") and x["path"].endswith(".md")
    )
    entries = []
    seen = set()
    import concurrent.futures

    def grab(path):
        raw_url = f"https://raw.githubusercontent.com/sebastianruder/NLP-progress/master/{path}"
        try:
            txt = fetch_text(raw_url)
            m = re.search(r"^#\s+(.+)$", txt, re.M)
            title = clean_title(m.group(1)) if m else Path(path).stem.replace("_", " ").title()
            slug = Path(path).stem
            url = f"https://nlpprogress.com/english/{slug}.html"
            out = [{"wiki_id": "nlp-progress", "title": title, "url": url, "kind": "article"}]
            # Also grab ## headings if they are subtasks (skip dataset tables / generic headings)
            for hm in re.finditer(r"^##\s+(.+)$", txt, re.M):
                sub = clean_title(hm.group(1))
                if sub and len(sub) > 3 and not re.search(r"^(table|dataset|benchmark|overview|evaluation|metric|results|references|english|other)", sub, re.I):
                    # Keep only clear subtasks/topics (not dataset acronyms with numbers)
                    if not re.search(r"\b(20\d\d|19\d\d|v\d|1\.0|2\.0)\b", sub):
                        out.append({"wiki_id": "nlp-progress", "title": sub, "url": url, "kind": "section"})
            return out
        except Exception:
            return []

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for batch in ex.map(grab, md_files):
            for item in batch:
                key = item["title"].lower()
                if key not in seen:
                    seen.add(key)
                    entries.append(item)
    return entries


def extract_prompting_guide():
    tree = fetch_json("https://api.github.com/repos/dair-ai/Prompt-Engineering-Guide/git/trees/main?recursive=1")["tree"]
    mdx_files = sorted(
        x["path"]
        for x in tree
        if x["path"].startswith("pages/")
        and x["path"].endswith(".en.mdx")
        and not any(x["path"].startswith(p) for p in ("pages/index", "pages/about", "pages/course", "pages/services", "pages/readings"))
    )
    entries = []
    seen = set()
    import concurrent.futures

    def grab(path):
        raw_url = f"https://raw.githubusercontent.com/dair-ai/Prompt-Engineering-Guide/main/{path}"
        try:
            req = urllib.request.Request(raw_url, headers={"User-Agent": UA, "Range": "bytes=0-1200"})
            with urllib.request.urlopen(req, timeout=15) as r:
                head = r.read().decode("utf-8", errors="replace")
            m = re.search(r"^#\s+(.+)$", head, re.M)
            web_path = path[len("pages/") : -len(".en.mdx")]
            title = clean_title(m.group(1)) if m else Path(web_path).name.replace("-", " ").replace("_", " ").title()
            url = f"https://www.promptingguide.ai/{web_path}"
            return {"wiki_id": "prompting-guide", "title": title, "url": url, "kind": "article"}
        except Exception:
            return None

    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as ex:
        for res in ex.map(grab, mdx_files):
            if res and res["title"] and len(res["title"]) > 2:
                key = res["title"].lower()
                if key not in seen:
                    seen.add(key)
                    entries.append(res)
    return entries


def extract_pathmind():
    sm = fetch_text("https://wiki.pathmind.com/sitemap.xml")
    urls = re.findall(r"<loc>(https://wiki\.pathmind\.com/[^<]+)</loc>", sm)
    entries = []
    seen = set()
    for url in sorted(set(urls)):
        slug = url.rstrip("/").split("/")[-1]
        if not slug or slug in ("about", "contact", "privacy", "terms", "glossary", "wiki"):
            continue
        title = slug.replace("-", " ").title()
        # Fix common acronyms
        for acr in ("Ai", "Ml", "Dl", "Nlp", "Rnn", "Cnn", "Lstm", "Gan", "Rbm", "Svm", "Pca", "Tf", "Idf", "F1", "Gpu", "Cpu", "Roi", "Api", "Bpe", "Gru", "Vae"):
            title = re.sub(rf"\b{acr}\b", acr.upper(), title)
        key = title.lower()
        if key not in seen:
            seen.add(key)
            entries.append({"wiki_id": "pathmind-ai-wiki", "title": title, "url": url, "kind": "article"})
    return entries


def extract_neel_mech_interp():
    html_text = fetch_text("https://www.neelnanda.io/mechanistic-interpretability/glossary")
    entries = []
    seen = set()
    base = "https://www.neelnanda.io/mechanistic-interpretability/glossary"
    # Extract headings (h2/h3/h4) and bold term definitions in <li><strong>Term</strong> or <li><b>Term</b>
    for m in re.finditer(r"<h([234])[^>]*>(.*?)</h\1>", html_text, re.S):
        title = clean_title(m.group(2))
        if not title or len(title) > 90 or "Dynalist" in title or title.lower() in ("introduction", "general", "references", "misc"):
            continue
        key = title.lower()
        if key not in seen:
            seen.add(key)
            entries.append({"wiki_id": "neel-mech-interp", "title": title, "url": base, "kind": "section"})

    for m in re.finditer(r"<li[^>]*>\s*(?:<p>)?\s*<(?:strong|b)[^>]*>(.*?)</(?:strong|b)>", html_text, re.S):
        title = clean_title(m.group(1))
        if not title or len(title) < 3 or len(title) > 75:
            continue
        if any(title.lower().startswith(p) for p in ("note:", "example", "eg ", "e.g.", "see ", "bonus", "intuitively", "warning", "caveat", "update", "important")):
            continue
        key = title.lower()
        if key not in seen:
            seen.add(key)
            entries.append({"wiki_id": "neel-mech-interp", "title": title, "url": base, "kind": "glossary-term"})
    return entries


def extract_aisafety_info():
    sm = fetch_text("https://aisafety.info/sitemap.xml")
    urls = re.findall(r"<loc>(https://aisafety\.info/questions/[^<]+)</loc>", sm)
    entries = []
    seen = set()
    for url in sorted(set(urls)):
        parts = url.rstrip("/").split("/")
        if len(parts) < 2:
            continue
        raw_slug = urllib.parse.unquote(parts[-1])
        title = raw_slug.replace("-", " ").strip()
        if not title or len(title) < 4:
            continue
        # Preserve original question title cleanly
        key = title.lower()
        if key not in seen:
            seen.add(key)
            entries.append({"wiki_id": "aisafety-info", "title": title, "url": url, "kind": "qa-article"})
    return entries


EXTRACTORS = {
    "wikipedia-ai": extract_wikipedia_ai,
    "scholarpedia-ml": extract_scholarpedia,
    "google-ml-glossary": extract_google_ml_glossary,
    "ml-glossary": extract_ml_glossary,
    "hf-llm-course": extract_hf_course,
    "d2l": extract_d2l,
    "jurafsky-martin-slp3": extract_slp3,
    "nlp-progress": extract_nlp_progress,
    "prompting-guide": extract_prompting_guide,
    "pathmind-ai-wiki": extract_pathmind,
    "neel-mech-interp": extract_neel_mech_interp,
    "aisafety-info": extract_aisafety_info,
}


def write_catalog_pages(meta_list):
    (VAULT / "d" / "source").mkdir(parents=True, exist_ok=True)
    (VAULT / "omn").mkdir(parents=True, exist_ok=True)

    # 1. /d/omn-wiki-catalog typed Naiad dataset page (per FORMAT.md)
    lines = [
        "---",
        "title: AI, ML, and NLP Wiki & Reference Catalog",
        "tags: [omn, catalog, dataset, meta]",
        "columns:",
        "  ID: text",
        "  Work: page",
        "  Kind: text",
        "  Scope: text",
        "  License: text",
        "  Indexed Titles: number",
        "  URL: text",
        "---",
        "",
        "# AI, ML, and NLP Wiki & Reference Catalog",
        "",
        "Structured dataset of open wikis, glossaries, courses, textbooks, and community guides surveyed to seed the `omn/` language-models and AI/ML/NLP subwiki.",
        "",
        "| ID | Work | Kind | Scope | License | Indexed Titles | URL |",
        "| --- | --- | --- | --- | --- | --: | --- |",
    ]
    total_titles = 0
    for m in meta_list:
        total_titles += m["indexed_titles"]
        lines.append(
            f"| `{m['id']}` | [[d:source/omn-{m['id']}|{m['name']}]] | {m['kind']} | {m['scope']} | {m['license']} | {m['indexed_titles']} | {m['url']} |"
        )
    lines.append(f"| **Total** | **{len(meta_list)} reference works** | | | | =SUM([Indexed Titles]) | |")
    lines.append("")
    (VAULT / "d" / "omn-wiki-catalog.md").write_text("\n".join(lines) + "\n", encoding="utf-8")

    # 2. Individual /d/source/omn-<id>.md pages (per FORMAT.md & wiki-catalog pattern)
    for m in meta_list:
        src_md = f"""---
title: "{m['name']}"
source: {m['url']}
license: {m['license']}
kind: {m['kind']}
tags: [omn, source-wiki, {m['id']}]
---

# {m['name']}

> [!infobox] {m['name']}
> ID: `{m['id']}`
> Kind: {m['kind']}
> Scope: {m['scope']}
> License: {m['license']}
> Indexed titles: {m['indexed_titles']}
> URL: {m['url']}

{m['description']}

## Role in `omn/`

This reference work is cataloged in [[d:omn-wiki-catalog]] and contributes 10 high-level articles (incorporating into existing `omn/` pages or creating new ones) plus its full article and section title index in [[omn/union-index|the omn/ Union Index]].
"""
        (VAULT / "d" / "source" / f"omn-{m['id']}.md").write_text(src_md, encoding="utf-8")

    # 3. omn/wiki-catalog.md page embedding the /d/ dataset
    ov_lines = [
        "---",
        "title: Catalog of AI, ML, and NLP Wikis and Reference Works",
        "type: catalog",
        "tags: [omn, catalog, meta]",
        "---",
        "",
        "# Catalog of AI, ML, and NLP Wikis and Reference Works",
        "",
        "This page catalogs the existing wikis, glossaries, open textbooks, task trackers, and specialist references surveyed in Iteration 1 of building the `omn/` subwiki (a superset of `concepts/` on `naiad.newpedia.net`).",
        "",
        "Structured dataset: ![[d:omn-wiki-catalog]]",
        "",
        "| # | Work | Kind | Scope | License | Indexed Titles | Source Page |",
        "| --: | --- | --- | --- | --- | --: | --- |",
    ]
    for i, m in enumerate(meta_list, 1):
        ov_lines.append(
            f"| {i} | [{m['name']}]({m['url']}) | `{m['kind']}` | {m['scope']} | {m['license']} | {m['indexed_titles']} | [[d:source/omn-{m['id']}|d:source/omn-{m['id']}]] |"
        )
    ov_lines.extend(
        [
            "",
            f"**Total indexed article/section titles extracted live:** {total_titles} across {len(meta_list)} reference works.",
            "",
            "## Selection criteria",
            "",
            "1. **Coverage breadth:** Spans classical statistical ML, deep learning, computational linguistics / NLP, modern LLMs & prompting, mechanistic interpretability, and AI safety/alignment.",
            "2. **Structured navigability:** Every entry exposes a verifiable live index of article or section titles with stable URLs so the [[omn/union-index|Union Index]] links directly to primary sources.",
            "3. **License awareness:** Openly licensed works (`CC-BY-SA-4.0`, `CC-BY-4.0`, `MIT`, `Apache-2.0`) are prioritized; `CC-BY-NC-SA` and web-reference works are cited and summarized in original prose rather than copied verbatim.",
            "",
            "## Connections",
            "",
            "- [[omn|omn/ Subwiki Home]]",
            "- [[omn/Contents|omn/ Contents]]",
            "- [[omn/union-index|Union Index]]",
            "- [[omn/literature-2000-2026|Literature Brainstorm (2000–2026)]]",
            "- [[d:omn-wiki-catalog|Dataset: omn-wiki-catalog]]",
        ]
    )
    (VAULT / "omn" / "wiki-catalog.md").write_text("\n".join(ov_lines) + "\n", encoding="utf-8")


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    all_entries = []
    meta_list = []

    for cat in CATALOG:
        wid = cat["id"]
        print(f"Extracting {wid} ({cat['name']})...")
        t0 = time.time()
        try:
            items = EXTRACTORS[wid]()
        except Exception as e:
            print(f"  ERROR extracting {wid}: {e}")
            items = []
        dt = time.time() - t0
        print(f"  -> {len(items)} titles in {dt:.1f}s")
        all_entries.extend(items)
        m = dict(cat)
        m["indexed_titles"] = len(items)
        meta_list.append(m)

    (RAW / "catalog_metadata.json").write_text(json.dumps(meta_list, indent=2), encoding="utf-8")
    (RAW / "catalog_indices.json").write_text(json.dumps(all_entries, indent=2), encoding="utf-8")
    write_catalog_pages(meta_list)
    print(f"DONE: {len(meta_list)} wikis, {len(all_entries)} total raw titles.")


if __name__ == "__main__":
    main()

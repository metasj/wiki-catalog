---
title: Dutch Wikipedia
source: https://nl.wikipedia.org/wiki/Hoofdpagina
license: CC-BY-SA-4.0
language: nl
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-nl]
---
# Dutch Wikipedia

> [!infobox] Dutch Wikipedia
> wiki_id: nl.wikipedia.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 2,236,762
> total_pages: 4,826,178
> files: 20
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://nl.wikipedia.org/w/api.php) (`api_json`)
- **hf_dataset**: [HuggingFaceFW/finewiki (HF)](https://huggingface.co/datasets/HuggingFaceFW/finewiki) (`parquet`)
- **hf_dataset**: [wikimedia/wikipedia (HF)](https://huggingface.co/datasets/wikimedia/wikipedia) (`parquet`)
- **kiwix_zim**: [Kiwix ZIM: wikipedia_nl_all (maxi)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_nl_all_maxi_2026-01.zim) (`zim`) — 2026-01-24
- **kiwix_zim**: [Kiwix ZIM: wikipedia_nl_all (mini)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_nl_all_mini_2026-04.zim) (`zim`) — 2026-04-24
- **kiwix_zim**: [Kiwix ZIM: wikipedia_nl_all (nopic)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_nl_all_nopic_2026-04.zim) (`zim`) — 2026-04-24
- **live_web**: [Live website](https://nl.wikipedia.org/wiki/Hoofdpagina) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/nlwiki/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wikipedias](https://wikistats.wmcloud.org/display.php?t=wikipedias) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.

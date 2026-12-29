---
title: Spanish Wikipedia
source: https://es.wikipedia.org/wiki/Wikipedia:Portada
license: CC-BY-SA-4.0
language: es
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-es]
---
# Spanish Wikipedia

> [!infobox] Spanish Wikipedia
> wiki_id: es.wikipedia.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 2,159,211
> total_pages: 8,780,780
> files: 0
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://es.wikipedia.org/w/api.php) (`api_json`)
- **hf_dataset**: [HuggingFaceFW/finewiki (HF)](https://huggingface.co/datasets/HuggingFaceFW/finewiki) (`parquet`)
- **hf_dataset**: [wikimedia/wikipedia (HF)](https://huggingface.co/datasets/wikimedia/wikipedia) (`parquet`)
- **kiwix_zim**: [Kiwix ZIM: wikipedia_es_all (maxi)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_es_all_maxi_2026-10.zim) (`zim`) — 2026-10-09
- **kiwix_zim**: [Kiwix ZIM: wikipedia_es_all (mini)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_es_all_mini_2026-10.zim) (`zim`) — 2026-10-09
- **kiwix_zim**: [Kiwix ZIM: wikipedia_es_all (nopic)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_es_all_nopic_2026-10.zim) (`zim`) — 2026-10-09
- **live_web**: [Live website](https://es.wikipedia.org/wiki/Wikipedia:Portada) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/eswiki/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wikipedias](https://wikistats.wmcloud.org/display.php?t=wikipedias) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.

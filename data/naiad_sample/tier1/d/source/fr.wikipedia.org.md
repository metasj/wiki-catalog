---
title: Wikipédia
source: https://fr.wikipedia.org/wiki/Wikip%C3%A9dia:Accueil_principal
license: CC-BY-SA-4.0
language: fr
tags: [tier-1, farm-wikimedia, engine-mediawiki, risk-clean, lang-fr]
---
# Wikipédia

> [!infobox] Wikipédia
> wiki_id: fr.wikipedia.org
> tier: 1
> kind: wiki
> engine: MediaWiki 1.48.0-wmf.9
> farm: wikimedia
> license: CC-BY-SA-4.0 (verified_api)
> good_pages: 2,797,517
> total_pages: 14,289,413
> files: 79,496
> risk_noise: clean (0/100, risk_noise_eval_v0.1.0)
> endangered: low (0/100, rescue_priority=0.0)
> engagement_mode: hf_dataset

## Known Sources & Mirrors
- **api_mediawiki**: [MediaWiki Action API](https://fr.wikipedia.org/w/api.php) (`api_json`)
- **hf_dataset**: [HuggingFaceFW/finewiki (HF)](https://huggingface.co/datasets/HuggingFaceFW/finewiki) (`parquet`)
- **hf_dataset**: [wikimedia/structured-wikipedia (Enterprise Parquet)](https://huggingface.co/datasets/wikimedia/structured-wikipedia) (`parquet`)
- **hf_dataset**: [wikimedia/wikipedia (HF)](https://huggingface.co/datasets/wikimedia/wikipedia) (`parquet`)
- **kiwix_zim**: [Kiwix ZIM: wikipedia_fr_all (maxi)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_fr_all_maxi_2026-05.zim) (`zim`) — 2026-05-18
- **kiwix_zim**: [Kiwix ZIM: wikipedia_fr_all (mini)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_fr_all_mini_2026-12.zim) (`zim`) — 2026-12-28
- **kiwix_zim**: [Kiwix ZIM: wikipedia_fr_all (nopic)](https://lb.download.kiwix.org/zim/wikipedia/wikipedia_fr_all_nopic_2026-05.zim) (`zim`) — 2026-05-18
- **live_web**: [Live website](https://fr.wikipedia.org/wiki/Wikip%C3%A9dia:Accueil_principal) (`html`)
- **mcp_server**: [wiki-mcp Wikimedia gateway](https://github.com/metasj/wiki-mcp) (`mcp`)
- **official_dump**: [Wikimedia Official XML Dumps](https://dumps.wikimedia.org/frwiki/latest/) (`mediawiki_xml_bz2`)
- **registry_ref**: [WikiStats table: wikipedias](https://wikistats.wmcloud.org/display.php?t=wikipedias) (`csv`)

## Risk + Noise & Endangered Status
- Risk+Noise: **0/100** (`clean`, evaluator `risk_noise_eval_v0.1.0`)
- Endangered: **0/100** (`low`), Rescue priority: **0.0**

## Healthiest Engagement Policy
- Preferred channel: `hf_dataset`
- Recommended rate limit: `1.0 req/s` with `maxlag=5`
- Notes: Prefer dumps.wikimedia.org, Wikimedia Enterprise Structured Contents (HF), or Kiwix ZIMs for bulk reads; use Wikimedia REST/Action API with maxlag=5 & descriptive User-Agent for incremental sync.

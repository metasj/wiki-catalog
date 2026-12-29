-- Living Wiki Library: 3-Shard Catalog Schema
-- Shared identically across tier1.db (Open Definition 2.1),
-- tier2.db (NC-SA Quarantine, no -ND), tier3.db (Global Knowledge Catalog, -ND & Future-PD),
-- and catalog_all.db (unified cross-tier index).

PRAGMA journal_mode = WAL;
PRAGMA synchronous = NORMAL;
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS wikis (
    wiki_id                TEXT PRIMARY KEY,   -- canonical normalized identifier (e.g. en.wikipedia.org, uesp.net)
    canonical_name         TEXT NOT NULL,
    canonical_url          TEXT NOT NULL,
    host                   TEXT NOT NULL,
    project_kind           TEXT NOT NULL DEFAULT 'wiki', -- wiki | media_wiki | wikibase | knowledge_graph | qa_corpus | collaborative_db | code_wiki_farm | encyclopedia
    engine                 TEXT NOT NULL DEFAULT 'unknown',
    engine_version         TEXT DEFAULT '',
    farm                   TEXT NOT NULL DEFAULT 'independent',
    language               TEXT DEFAULT '',
    topic                  TEXT DEFAULT '',

    -- Licensing & Shard Assignment
    tier                   INTEGER NOT NULL CHECK (tier IN (1, 2, 3)),
    license_spdx           TEXT NOT NULL DEFAULT 'Unknown',
    license_raw            TEXT DEFAULT '',
    license_confidence     TEXT NOT NULL DEFAULT 'unknown', -- verified_api | farm_default | curated_list | inferred | unknown

    -- Scale & Activity Telemetry
    good_pages             INTEGER DEFAULT 0,
    total_pages            INTEGER DEFAULT 0,
    edits                  INTEGER DEFAULT 0,
    files_count            INTEGER DEFAULT 0,
    users_count            INTEGER DEFAULT 0,
    active_users           INTEGER DEFAULT 0,
    admins_count           INTEGER DEFAULT 0,
    stub_ratio             REAL DEFAULT 0.0,
    http_status            INTEGER DEFAULT 0,
    last_polled_at         TEXT DEFAULT '',

    -- Entity Resolution & Fork Canonicalization
    wikidata_qid           TEXT DEFAULT '',
    canonical_fork_of      TEXT DEFAULT '',    -- JSON list of superseded origin hosts (e.g. Fandom)
    superseded_by          TEXT DEFAULT '',    -- canonical wiki_id if this entry is a superseded fork

    -- Endangered Status (for WikiTeam / archival prioritization)
    endangered_score       INTEGER NOT NULL DEFAULT 0, -- 0..100
    endangered_level       TEXT NOT NULL DEFAULT 'unknown', -- critical | high | elevated | low | archived_only | unknown
    endangered_reasons     TEXT NOT NULL DEFAULT '[]', -- JSON array of explicit risk factors
    rescue_priority        REAL NOT NULL DEFAULT 0.0,  -- endangered_score * log10(max(good_pages,1)+1)

    -- Healthiest Engagement Protocol
    engagement_mode        TEXT NOT NULL DEFAULT 'mediawiki_api_polite',
    engagement_json        TEXT NOT NULL DEFAULT '{}', -- JSON: robots.txt, agents.md, llms.txt, maxlag, rest_api, datadump, recommended_rps, notes

    -- First-Pass Risk + Noise Evaluation & Default Suppression Longlist
    risk_noise_score       INTEGER NOT NULL DEFAULT 0, -- 0..100 composite score (higher = riskier/noisier)
    risk_noise_level       TEXT NOT NULL DEFAULT 'clean', -- clean | caution | noisy | suppressed
    risk_noise_signals     TEXT NOT NULL DEFAULT '[]', -- JSON array of explicit signal tags
    risk_noise_eval_version TEXT NOT NULL DEFAULT '',  -- e.g. risk_noise_eval_v0.1.0
    default_listed         INTEGER NOT NULL DEFAULT 1 CHECK (default_listed IN (0, 1)), -- 0 = suppressed longlist (excluded from default FTS5)

    -- Tier 3 / Future Public Domain Integration Readiness ("Longest Now")
    pd_horizon_notes       TEXT DEFAULT '',
    estimated_pd_year      INTEGER,
    cultural_snapshot_status TEXT DEFAULT 'unknown', -- full_dump | partial_warc | wayback_only | common_crawl_only | none_known | unknown
    integration_readiness  TEXT DEFAULT 'unknown',   -- drop_in_mediawiki_xml | structured_api_export | html_warc_extraction | custom_parser_needed | manual_negotiation | unknown

    updated_at             TEXT NOT NULL
);

CREATE INDEX IF NOT EXISTS idx_wikis_tier ON wikis(tier);
CREATE INDEX IF NOT EXISTS idx_wikis_farm ON wikis(farm);
CREATE INDEX IF NOT EXISTS idx_wikis_host ON wikis(host);
CREATE INDEX IF NOT EXISTS idx_wikis_lang ON wikis(language);
CREATE INDEX IF NOT EXISTS idx_wikis_license ON wikis(license_spdx);
CREATE INDEX IF NOT EXISTS idx_wikis_good_pages ON wikis(good_pages DESC);
CREATE INDEX IF NOT EXISTS idx_wikis_endangered ON wikis(endangered_score DESC);
CREATE INDEX IF NOT EXISTS idx_wikis_rescue ON wikis(rescue_priority DESC);
CREATE INDEX IF NOT EXISTS idx_wikis_superseded ON wikis(superseded_by);
CREATE INDEX IF NOT EXISTS idx_wikis_risk_noise ON wikis(risk_noise_score DESC);
CREATE INDEX IF NOT EXISTS idx_wikis_default_listed ON wikis(default_listed, tier, good_pages DESC);

CREATE VIEW IF NOT EXISTS wikis_default AS
SELECT * FROM wikis WHERE default_listed = 1;

CREATE VIEW IF NOT EXISTS wikis_suppressed_longlist AS
SELECT wiki_id, host, tier, farm, risk_noise_score, risk_noise_level, risk_noise_signals, risk_noise_eval_version, updated_at
FROM wikis WHERE default_listed = 0;

CREATE TABLE IF NOT EXISTS wiki_sources (
    id            INTEGER PRIMARY KEY AUTOINCREMENT,
    wiki_id       TEXT NOT NULL REFERENCES wikis(wiki_id) ON DELETE CASCADE,
    source_type   TEXT NOT NULL, -- live_web | api_mediawiki | api_rest | api_sparql | official_dump | ia_wikiteam | kiwix_zim | hf_dataset | github_dataset | fork_origin | fork_destination | cultural_snapshot | registry_ref | mcp_server | bot_policy
    url           TEXT NOT NULL,
    label         TEXT DEFAULT '',
    format        TEXT DEFAULT '',
    snapshot_date TEXT DEFAULT '',
    size_bytes    INTEGER DEFAULT 0,
    notes         TEXT DEFAULT '',
    UNIQUE(wiki_id, source_type, url)
);

CREATE INDEX IF NOT EXISTS idx_sources_wiki ON wiki_sources(wiki_id);
CREATE INDEX IF NOT EXISTS idx_sources_type ON wiki_sources(source_type);

CREATE TABLE IF NOT EXISTS wiki_aliases (
    alias_host    TEXT PRIMARY KEY,
    wiki_id       TEXT NOT NULL REFERENCES wikis(wiki_id) ON DELETE CASCADE,
    relation      TEXT NOT NULL -- fork_origin | redirect | mirror | lang_subpath | former_domain
);

CREATE INDEX IF NOT EXISTS idx_aliases_wiki ON wiki_aliases(wiki_id);

CREATE TABLE IF NOT EXISTS catalog_meta (
    key           TEXT PRIMARY KEY,
    value         TEXT NOT NULL,
    updated_at    TEXT NOT NULL
);

-- Default FTS5 index: populated strictly with `default_listed = 1` entries so risky/noisy items
-- never appear in default searches while remaining tracked in `wikis_suppressed_longlist`.
CREATE VIRTUAL TABLE IF NOT EXISTS wikis_fts USING fts5(
    wiki_id UNINDEXED,
    canonical_name,
    host,
    farm,
    language,
    topic,
    license_spdx,
    endangered_reasons
);

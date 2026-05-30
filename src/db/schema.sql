CREATE TABLE IF NOT EXISTS sessions (
    id SERIAL PRIMARY KEY,
    session_id TEXT NOT NULL UNIQUE,
    topic TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'pending',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS research_runs (
    id SERIAL PRIMARY KEY,
    session_id TEXT NOT NULL REFERENCES sessions(session_id) ON DELETE CASCADE,
    iteration INTEGER NOT NULL,
    research_output TEXT,
    critique TEXT,
    gaps JSONB,
    quality_score FLOAT DEFAULT 0.0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS agent_memory (
    id SERIAL PRIMARY KEY,
    session_id TEXT NOT NULL REFERENCES sessions(session_id) ON DELETE CASCADE,
    key TEXT NOT NULL,
    value TEXT,
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    UNIQUE(session_id, key)
);

CREATE INDEX IF NOT EXISTS idx_research_runs_session_id
ON research_runs(session_id);

CREATE INDEX IF NOT EXISTS idx_agent_memory_session_id
ON agent_memory(session_id);

-- ============================================
-- SESSIONS TABLE
-- ============================================

CREATE TABLE IF NOT EXISTS sessions (

    id SERIAL PRIMARY KEY,

    session_id TEXT NOT NULL UNIQUE,

    topic TEXT NOT NULL,

    status TEXT NOT NULL DEFAULT 'pending',

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);



-- ============================================
-- RESEARCH RUNS TABLE
-- ============================================

CREATE TABLE IF NOT EXISTS research_runs (

    id SERIAL PRIMARY KEY,

    session_id TEXT NOT NULL,

    iteration INTEGER NOT NULL,

    research_output TEXT,

    critique TEXT,

    gaps JSONB,

    quality_score FLOAT DEFAULT 0.0,

    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_session
        FOREIGN KEY(session_id)
        REFERENCES sessions(session_id)
        ON DELETE CASCADE
);



-- ============================================
-- AGENT MEMORY TABLE
-- ============================================

CREATE TABLE IF NOT EXISTS agent_memory (

    id SERIAL PRIMARY KEY,

    session_id TEXT NOT NULL,

    key TEXT NOT NULL,

    value TEXT,

    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),

    CONSTRAINT fk_memory_session
        FOREIGN KEY(session_id)
        REFERENCES sessions(session_id)
        ON DELETE CASCADE,

    CONSTRAINT unique_memory_key
        UNIQUE(session_id, key)
);



-- ============================================
-- INDEXES
-- ============================================

CREATE INDEX IF NOT EXISTS idx_sessions_session_id
ON sessions(session_id);

CREATE INDEX IF NOT EXISTS idx_research_runs_session_id
ON research_runs(session_id);

CREATE INDEX IF NOT EXISTS idx_agent_memory_session_id
ON agent_memory(session_id);
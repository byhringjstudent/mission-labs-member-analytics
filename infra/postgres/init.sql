CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE IF NOT EXISTS members (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE,
    skill_area VARCHAR(255),
    outreach_interest VARCHAR(255),
    ministry_business_category VARCHAR(255),
    location_community_served VARCHAR(255),
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS engagement_events (
    id SERIAL PRIMARY KEY,
    member_id INTEGER REFERENCES members(id),
    source VARCHAR(100) NOT NULL,
    event_type VARCHAR(100),
    attendance_status VARCHAR(100),
    engagement_level VARCHAR(100),
    follow_up_needed BOOLEAN DEFAULT FALSE,
    donation_amount NUMERIC(10,2),
    notes TEXT,
    occurred_at TIMESTAMPTZ,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS document_chunks (
    id SERIAL PRIMARY KEY,
    source VARCHAR(100) NOT NULL,
    title VARCHAR(255),
    content TEXT NOT NULL,
    embedding VECTOR(384),
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE INDEX IF NOT EXISTS idx_engagement_source ON engagement_events(source);
CREATE INDEX IF NOT EXISTS idx_engagement_level ON engagement_events(engagement_level);
CREATE INDEX IF NOT EXISTS idx_members_email ON members(email);

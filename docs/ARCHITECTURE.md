# Mission Labs Member Analytics Architecture

## System Overview

The system uses a modular monorepo:

- `apps/api`: FastAPI backend for ETL, analytics, RAG ingestion, and dashboard APIs.
- `apps/web`: React/Vite frontend dashboard.
- `infra/postgres`: PostgreSQL and pgvector setup.
- `data/sample`: Sample data sources for demo ingestion.

## Pipeline

### 1. Extract

Connectors collect raw activity data from:

- CSV exports
- Google Calendar
- RSVP forms
- QR code scans
- Donation/support forms
- Newsletter platforms
- Meeting notes
- Social media or website forms

### 2. Transform

Raw data is normalized into consistent member engagement records.

Example normalized fields:

- `member_name`
- `email`
- `source`
- `event_type`
- `skill_area`
- `outreach_interest`
- `attendance_status`
- `engagement_level`
- `follow_up_needed`
- `ministry_business_category`
- `location_community_served`

### 3. Load

Structured records are stored in PostgreSQL.

Semantic notes, meeting summaries, event descriptions, and outreach text are embedded and stored in a vector table for RAG retrieval.

### 4. Analyze

The backend computes engagement metrics:

- Total members
- Active members
- RSVPs
- Attendance rate
- Donation total
- Follow-up queue
- High-engagement members
- Ministry/business category trends

### 5. Dashboard

The React dashboard shows current Mission Labs engagement insights.

## Future AI Layer

A RAG agent can answer questions like:

- Which members should Mission Labs follow up with this week?
- Which events are generating the most engagement?
- Which skill areas are most represented in the member base?
- Which outreach categories need more attention?

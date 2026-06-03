# Mission Labs Member Analytics Program

A modern ETL + RAG analytics starter project for Mission Labs.

This application extracts Mission Labs activity data such as RSVPs, event attendance, donations, QR scans, newsletter clicks, member profiles, meeting notes, websites/forms, and social posts. It transforms the raw data into structured engagement records, stores analytics data in PostgreSQL, stores semantic content in a vector-enabled database, and exposes insights through an API and dashboard.

## Portfolio Goal

This project demonstrates:

- Python backend development
- FastAPI REST API architecture
- PostgreSQL data modeling
- ETL pipeline design
- AI/RAG ingestion architecture
- Vector search with pgvector
- React + Vite dashboard development
- Docker-based local development
- GitHub-ready monorepo organization

## Architecture

```text
mission-labs-member-analytics/
├── apps/
│   ├── api/          # FastAPI backend, ETL, analytics, RAG endpoints
│   └── web/          # React/Vite dashboard
├── data/
│   └── sample/       # Sample CSV/JSON inputs
├── docs/             # Architecture and project docs
├── infra/
│   └── postgres/     # Database initialization scripts
├── packages/
│   └── shared/       # Shared constants/types
└── docker-compose.yml
```

## Core Data Flow

```text
Extract → Transform → Load → Embed → Search → Dashboard Insights
```

Sources:

- Event RSVPs
- Google Calendar events
- Member profiles
- Donation/support forms
- QR code scans
- Newsletter clicks
- Meeting notes
- Website/forms
- Social posts

Transformed categories:

- Member name
- Event type
- Skill area
- Outreach interest
- Attendance status
- Engagement level
- Follow-up needed
- Ministry/business category
- Location/community served

Load targets:

- PostgreSQL for structured analytics
- pgvector/vector store for semantic RAG search

## Local Setup

### 1. Clone your GitHub repo

```bash
git clone https://github.com/YOUR_USERNAME/mission-labs-member-analytics.git
cd mission-labs-member-analytics
```

### 2. Start the database

```bash
docker compose up -d db
```

### 3. Start the API

```bash
cd apps/api
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

API docs:

```text
http://localhost:8000/docs
```

### 4. Start the frontend

```bash
cd apps/web
npm install
npm run dev
```

Frontend:

```text
http://localhost:5173
```

## Demo ETL Run

After starting the API and database:

```bash
cd apps/api
python -m app.workers.run_sample_etl
```

Then visit:

```text
http://localhost:5173
```

## Suggested GitHub Repository Setup

```bash
mkdir mission-labs-member-analytics
cd mission-labs-member-analytics
git init
git add .
git commit -m "Initial Mission Labs member analytics platform scaffold"
gh repo create mission-labs-member-analytics --public --source=. --remote=origin --push
```

If you do not use GitHub CLI:

```bash
git remote add origin https://github.com/YOUR_USERNAME/mission-labs-member-analytics.git
git branch -M main
git push -u origin main
```

## Roadmap

- Add Google Calendar API connector
- Add newsletter provider connector
- Add donation/support form connector
- Add QR scan ingestion endpoint
- Add automated weekly digest generation
- Add member follow-up recommendations
- Add RAG chat interface
- Add role-based login
- Add deployment to Render, Railway, Fly.io, or AWS

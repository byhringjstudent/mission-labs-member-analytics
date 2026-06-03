import { useEffect, useState } from 'react'
import { Activity, CalendarCheck, DollarSign, Users, AlertCircle, Search } from 'lucide-react'
import type { AnalyticsSummary } from './types/analytics'
import { getAnalyticsSummary, searchRag } from './lib/api'

function MetricCard({ title, value, icon }: { title: string; value: string | number; icon: React.ReactNode }) {
  return (
    <div className="card metric-card">
      <div>
        <p className="muted">{title}</p>
        <h2>{value}</h2>
      </div>
      <div className="icon">{icon}</div>
    </div>
  )
}

function App() {
  const [summary, setSummary] = useState<AnalyticsSummary | null>(null)
  const [query, setQuery] = useState('follow up')
  const [results, setResults] = useState<any[]>([])
  const [error, setError] = useState<string | null>(null)

  useEffect(() => {
    getAnalyticsSummary()
      .then(setSummary)
      .catch((err) => setError(err.message))
  }, [])

  async function handleSearch() {
    const data = await searchRag(query)
    setResults(data)
  }

  return (
    <main className="page">
      <section className="hero">
        <p className="eyebrow">Mission Labs Intelligence Digest</p>
        <h1>Member Analytics Program</h1>
        <p>
          Extract member activity, transform it into engagement metrics, and load structured analytics
          plus semantic content for RAG-powered insights.
        </p>
      </section>

      {error && <div className="error">{error}</div>}

      <section className="grid">
        <MetricCard title="Total Members" value={summary?.total_members ?? '—'} icon={<Users />} />
        <MetricCard title="Engagement Events" value={summary?.total_events ?? '—'} icon={<Activity />} />
        <MetricCard title="RSVPs" value={summary?.total_rsvps ?? '—'} icon={<CalendarCheck />} />
        <MetricCard title="Attended" value={summary?.attended_events ?? '—'} icon={<CalendarCheck />} />
        <MetricCard title="Follow-ups Needed" value={summary?.follow_ups_needed ?? '—'} icon={<AlertCircle />} />
        <MetricCard title="Donation Total" value={`$${summary?.donation_total ?? 0}`} icon={<DollarSign />} />
      </section>

      <section className="card">
        <h2>Engagement Rate</h2>
        <div className="bar">
          <span style={{ width: `${summary?.engagement_rate ?? 0}%` }} />
        </div>
        <p className="muted">{summary?.engagement_rate ?? 0}% attended engagement events</p>
      </section>

      <section className="card">
        <h2>RAG Search Starter</h2>
        <p className="muted">
          Search meeting notes, outreach notes, and semantic document chunks. This starter uses keyword search;
          the next version should add embeddings and pgvector similarity search.
        </p>
        <div className="search-row">
          <input value={query} onChange={(e) => setQuery(e.target.value)} />
          <button onClick={handleSearch}><Search size={16} /> Search</button>
        </div>
        <div className="results">
          {results.map((result) => (
            <article key={result.id} className="result">
              <strong>{result.title}</strong>
              <p>{result.content}</p>
            </article>
          ))}
        </div>
      </section>
    </main>
  )
}

export default App

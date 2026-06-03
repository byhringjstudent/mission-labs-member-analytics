import type { AnalyticsSummary } from '../types/analytics'

const API_BASE_URL = 'http://localhost:8000'

export async function getAnalyticsSummary(): Promise<AnalyticsSummary> {
  const response = await fetch(`${API_BASE_URL}/api/analytics/summary`)
  if (!response.ok) {
    throw new Error('Failed to load analytics summary')
  }
  return response.json()
}

export async function searchRag(query: string) {
  const response = await fetch(`${API_BASE_URL}/api/rag/search?q=${encodeURIComponent(query)}`)
  if (!response.ok) {
    throw new Error('Failed to search RAG content')
  }
  return response.json()
}

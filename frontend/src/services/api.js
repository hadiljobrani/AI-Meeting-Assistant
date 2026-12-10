const API_URL = import.meta.env.VITE_API_URL || 'http://127.0.0.1:8000'

// Fonction commune : appelle le backend et gère les erreurs
async function request(path, options) {
  let response
  try {
    response = await fetch(`${API_URL}${path}`, options)
  } catch {
    throw new Error('Backend injoignable : vérifie que uvicorn est lancé.')
  }
  if (!response.ok) {
    const body = await response.json().catch(() => null)
    const detail = typeof body?.detail === 'string' ? body.detail : null
    throw new Error(detail || `Erreur du serveur (${response.status})`)
  }
  return response.json()
}

// POST /meetings : envoyer l'audio et le formulaire
export function createMeeting({ title, date, language, file }) {
  const form = new FormData()
  form.append('title', title)
  form.append('date', date)
  form.append('language', language)
  form.append('file', file)
  return request('/meetings', { method: 'POST', body: form })
}

// GET /meetings : la liste des réunions
export function listMeetings() {
  return request('/meetings')
}

// GET /meetings/{id} : une réunion complète
export function getMeeting(id) {
  return request(`/meetings/${id}`)
}

// POST /ask : poser une question sur les réunions
export function askQuestion(question) {
  return request('/ask', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ question }),
  })
}
// GET /meetings/{id}/pdf : adresse du PDF
export function getPdfUrl(id) {
  return `${API_URL}/meetings/${id}/pdf`
}
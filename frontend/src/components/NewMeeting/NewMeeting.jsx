import { useState } from 'react'
import { Play, CalendarDays, Globe, Type, CloudUpload, BarChart3 } from 'lucide-react'
import { createMeeting } from '../../services/api'
import './NewMeeting.css'

const EXTENSIONS = ['mp3', 'wav', 'm4a', 'webm']
const MAX_MB = 25

function NewMeeting({ onCreated }) {
  const [title, setTitle] = useState('')
  const [date, setDate] = useState(new Date().toLocaleDateString('en-CA'))
  const [language, setLanguage] = useState('fr')
  const [file, setFile] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')

  function chooseFile(selected) {
    if (!selected) return
    const ext = selected.name.split('.').pop().toLowerCase()
    if (!EXTENSIONS.includes(ext)) {
      setFile(null)
      setError('Format non accepté (MP3, WAV, M4A, WEBM)')
      return
    }
    if (selected.size > MAX_MB * 1024 * 1024) {
      setFile(null)
      setError(`Fichier trop lourd (limite ${MAX_MB} Mo)`)
      return
    }
    setError('')
    setFile(selected)
  }

  function handleDrop(e) {
    e.preventDefault()
    if (!loading) chooseFile(e.dataTransfer.files[0])
  }

  async function handleSubmit(e) {
    e.preventDefault()
    if (!title.trim() || !date || !file) {
      setError('Remplis le titre, la date et choisis un fichier audio.')
      return
    }
    setError('')
    setLoading(true)
    try {
      const meeting = await createMeeting({ title: title.trim(), date, language, file })
      onCreated?.(meeting)
      setTitle('')
      setFile(null)
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="card new-meeting">
      <h2>
        <span className="nm-icon"><Play size={16} /></span> Nouvelle réunion
      </h2>
      <form onSubmit={handleSubmit}>
        <div className="form-row">
          <label>
            <span className="label-text"><Type size={16} /> Titre de la réunion</span>
            <input type="text" placeholder="Ex : Réunion projet" value={title}
              onChange={(e) => setTitle(e.target.value)} />
          </label>
          <label>
            <span className="label-text"><CalendarDays size={16} /> Date</span>
            <input type="date" value={date} onChange={(e) => setDate(e.target.value)} />
          </label>
          <label>
            <span className="label-text"><Globe size={16} /> Langue</span>
            <select value={language} onChange={(e) => setLanguage(e.target.value)}>
              <option value="fr">🇫🇷 Français</option>
              <option value="ar">🇹🇳 Arabe</option>
              <option value="en">🇬🇧 Anglais</option>
            </select>
          </label>
        </div>

        <label className="dropzone" onDragOver={(e) => e.preventDefault()} onDrop={handleDrop}>
          <CloudUpload size={36} color="#5b3fd9" />
          <strong>{file ? file.name : 'Glissez votre fichier audio ici'}</strong>
          <small>Limite 25 Mo • MP3, WAV, M4A, WEBM</small>
          <input type="file" accept=".mp3,.wav,.m4a,.webm" hidden disabled={loading}
            onChange={(e) => {
              chooseFile(e.target.files[0])
              e.target.value = ''
            }} />
        </label>

        {error && <p className="form-error">{error}</p>}
        {loading && <p className="form-loading">Analyse en cours... Ne ferme pas la page.</p>}

        <button type="submit" className="analyze-btn" disabled={loading}>
          <BarChart3 size={18} />
          {loading ? 'Analyse en cours...' : 'Analyser la réunion'}
        </button>
      </form>
    </section>
  )
}

export default NewMeeting
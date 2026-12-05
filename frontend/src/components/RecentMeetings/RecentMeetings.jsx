import { useEffect, useState } from 'react'
import { History, CalendarDays, ChevronRight } from 'lucide-react'
import { listMeetings } from '../../services/api'
import './RecentMeetings.css'

const formatDate = (d) => d.split('-').reverse().join('/')

function RecentMeetings({ refreshKey, onSelect }) {
  const [meetings, setMeetings] = useState([])
  const [error, setError] = useState('')
  const [showAll, setShowAll] = useState(false)

  useEffect(() => {
    listMeetings()
      .then((data) => { setMeetings(data); setError('') })
      .catch((err) => setError(err.message))
  }, [refreshKey])

  const visible = showAll ? meetings : meetings.slice(0, 3)

  return (
    <section className="recent">
      <div className="recent-head">
        <h2><History size={20} /> Réunions récentes</h2>
        <button type="button" className="see-all" onClick={() => setShowAll(!showAll)}>
          {showAll ? 'Voir moins' : 'Voir tout →'}
        </button>
      </div>
      {error && <p className="recent-error">{error}</p>}
      {!error && meetings.length === 0 && <p>Aucune réunion pour le moment.</p>}
      {visible.map((m) => (
        <button type="button" className="recent-item" key={m.id} onClick={() => onSelect?.(m.id)}>
          <span className="recent-title">
            <CalendarDays size={18} /> {m.title} - {formatDate(m.date)}
          </span>
          <span className="tag blue">Résumé</span>
          <span className="tag green">{m.nb_decisions} décisions</span>
          <span className="tag orange">{m.nb_tasks} tâches</span>
          <ChevronRight size={20} className="chevron" />
        </button>
      ))}
    </section>
  )
}

export default RecentMeetings
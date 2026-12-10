import { useState } from 'react'
import { BarChart3, FileText, CheckCheck, ListChecks, AudioLines } from 'lucide-react'
import './MeetingResults.css'
import PdfButton from '../PdfButton/PdfButton'

const tabs = [
  { name: 'Résumé', Icon: FileText },
  { name: 'Décisions', Icon: CheckCheck },
  { name: 'Tâches', Icon: ListChecks },
  { name: 'Transcription', Icon: AudioLines },
]

function MeetingResults({ meeting }) {
  const [activeTab, setActiveTab] = useState('Résumé')

  function renderContent() {
    if (!meeting) return <p>Analyse un audio ou clique sur une réunion récente.</p>
    if (activeTab === 'Résumé') {
      return (
        <>
          <p>{meeting.summary}</p>
          <p><strong>Participants : </strong>{meeting.participants.join(', ') || 'Non précisé'}</p>
        </>
      )
    }
    if (activeTab === 'Décisions') {
      if (meeting.decisions.length === 0) return <p>Aucune décision détectée.</p>
      return <ul>{meeting.decisions.map((d, i) => <li key={i}>{d}</li>)}</ul>
    }
    if (activeTab === 'Tâches') {
      if (meeting.tasks.length === 0) return <p>Aucune tâche détectée.</p>
      return (
        <table className="tasks-table">
          <thead>
            <tr><th>Tâche</th><th>Responsable</th><th>Échéance</th></tr>
          </thead>
          <tbody>
            {meeting.tasks.map((t, i) => (
              <tr key={i}><td>{t.task}</td><td>{t.responsible}</td><td>{t.deadline}</td></tr>
            ))}
          </tbody>
        </table>
      )
    }
    return <p className="transcript">{meeting.transcript}</p>
  }

  return (
    <section className="card results">
      <h2><BarChart3 size={24} className="res-icon" /> Résultats de la réunion</h2>
      <div className="tabs">
        {tabs.map(({ name, Icon }) => (
          <button type="button" key={name}
            className={name === activeTab ? 'tab active' : 'tab'}
            onClick={() => setActiveTab(name)}>
            <Icon size={18} className="tab-icon" /> {name}
          </button>
        ))}
      </div>
      <div className="summary">
        <h3>{meeting ? `${activeTab} : ${meeting.title}` : 'Résumé de la réunion'}</h3>
        {renderContent()}
      </div>
      {meeting && <PdfButton meetingId={meeting.id} />}

    </section>
  )
}

export default MeetingResults
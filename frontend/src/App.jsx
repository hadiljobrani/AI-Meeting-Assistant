import { useState } from 'react'
import Sidebar from './components/Sidebar/Sidebar'
import Header from './components/Header/Header'
import ProgressSteps from './components/ProgressSteps/ProgressSteps'
import NewMeeting from './components/NewMeeting/NewMeeting'
import MeetingResults from './components/MeetingResults/MeetingResults'
import RAGAssistant from './components/RAGAssistant/RAGAssistant'
import RecentMeetings from './components/RecentMeetings/RecentMeetings'
import { getMeeting } from './services/api'

function App() {
  const [meeting, setMeeting] = useState(null)
  const [refreshKey, setRefreshKey] = useState(0)

  function handleCreated(newMeeting) {
    setMeeting(newMeeting)
    setRefreshKey((k) => k + 1)
  }

  async function handleSelect(id) {
    try {
      setMeeting(await getMeeting(id))
      document.getElementById('resultats').scrollIntoView({ behavior: 'smooth' })
    } catch (err) {
      alert(err.message)
    }
  }

  return (
    <div className="app">
      <Sidebar />
      <main className="main">
        <div id="accueil"><Header /></div>
        <ProgressSteps />
        <div id="nouvelle"><NewMeeting onCreated={handleCreated} /></div>
        <div id="resultats"><MeetingResults meeting={meeting} /></div>
        <RAGAssistant />
        <div id="historique">
          <RecentMeetings refreshKey={refreshKey} onSelect={handleSelect} />
        </div>
      </main>
    </div>
  )
}

export default App

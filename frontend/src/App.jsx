import Sidebar from './components/Sidebar/Sidebar'
import Header from './components/Header/Header'
import ProgressSteps from './components/ProgressSteps/ProgressSteps'
import NewMeeting from './components/NewMeeting/NewMeeting'
import MeetingResults from './components/MeetingResults/MeetingResults'
import RAGAssistant from './components/RAGAssistant/RAGAssistant'
import RecentMeetings from './components/RecentMeetings/RecentMeetings'

function App() {
  return (
    <div className="app">
      <Sidebar />
      <main className="main">
        <Header />
        <ProgressSteps />
        <NewMeeting />
        <MeetingResults />
        <RAGAssistant />
        <RecentMeetings />
      </main>
    </div>
  )
}

export default App

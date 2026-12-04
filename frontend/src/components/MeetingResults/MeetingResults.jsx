import './MeetingResults.css'
const tabs = ['Résumé', 'Décisions', 'Tâches', 'Transcription']
function MeetingResults() {
 return (
 <section className="card results">
 <h2>Résultats de la réunion</h2>
 <div className="tabs">
 {tabs.map((t, i) => (
 <span key={t} className={i === 0 ? 'tab active' : 'tab'}>{t}</span>
 ))}
 </div>
 <div className="summary">
 <h3>Résumé de la réunion</h3>
 <p>
 Voici un résumé automatique de votre réunion. Il contient les points clés
 et les informations importantes.
 </p>
 </div>
 </section>
 )
}
export default MeetingResults
import './RecentMeetings.css'
function RecentMeetings() {
  return (
    <section className="recent">
      <div className="recent-head">
        <h2>◷ Réunions récentes</h2>
        <span className="see-all">Voir tout →</span>
      </div>
      <div className="recent-item">
        <span className="recent-title">▦ Réunion projet - 03/12/2026</span>
        <span className="tag blue">Résumé</span>
        <span className="tag green">3 décisions</span>
        <span className="tag orange">5 tâches</span>
        <span className="chevron">›</span>
      </div>
    </section>
  )
}
export default RecentMeetings
import './NewMeeting.css'
function NewMeeting() {
  return (
    <section className="card new-meeting">
      <h2><span className="nm-icon">▶</span> Nouvelle réunion</h2>
      <div className="form-row">
        <label>Titre de la réunion
          <input type="text" placeholder="Ex : Réunion projet" />
        </label>
        <label>Date
          <input type="text" defaultValue="2026/12/03" />
        </label>
        <label>Langue
          <select defaultValue="fr">
            <option value="fr">Français</option>
          </select>
        </label>
      </div>
      <div className="dropzone">
        <div className="dropzone-icon">☁</div>
        <strong>Glissez votre fichier audio ici</strong>
        <small>Limite 25 Mo • MP3, WAV, M4A, WEBM</small>
      </div>
      <button className="analyze-btn">Analyser la réunion</button>
    </section>
  )
}
export default NewMeeting
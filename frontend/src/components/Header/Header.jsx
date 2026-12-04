import './Header.css'
function Header() {
  return (
    <header className="header">
      <div>
        <h1>Bienvenue sur <span>AI Meeting Assistant</span></h1>
        <p>
          Importez votre audio, analysez votre réunion et obtenez un résumé intelligent.
        </p>
      </div>
      <div className="header-date">▦ 3 décembre 2026</div>
    </header>
  )
}
export default Header
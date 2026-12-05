import { CalendarDays } from 'lucide-react'
import './Header.css'

function Header() {
  const today = new Date().toLocaleDateString('fr-FR', {
    day: 'numeric', month: 'long', year: 'numeric',
  })

  return (
    <header className="header">
      <div>
        <h1>
          Bienvenue sur <span>AI Meeting Assistant</span> <span className="wave">👋</span>
        </h1>
        <p>Importez votre audio, analysez votre réunion et obtenez un résumé intelligent.</p>
      </div>
      <div className="header-date">
        <CalendarDays size={18} />
        <span>{today}</span>
      </div>
    </header>
  )
}

export default Header
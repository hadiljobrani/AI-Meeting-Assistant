import { useState } from 'react'
import { Home, Plus, History } from 'lucide-react'
import './Sidebar.css'

const links = [
  { id: 'accueil', label: 'Accueil', Icon: Home },
  { id: 'nouvelle', label: 'Nouvelle réunion', Icon: Plus },
  { id: 'historique', label: 'Historique', Icon: History },
]

function Sidebar() {
  const [active, setActive] = useState('accueil')
  return (
    <aside className="sidebar">
      <div className="sidebar-logo">
        <img src="/logo.jpg" alt="AI Meeting Assistant" className="logo-img" />
        <h2>AI Meeting<br />Assistant</h2>
      </div>

      <nav className="sidebar-nav">
        {links.map(({ id, label, Icon }) => (
          <a key={id} href={`#${id}`}
            className={active === id ? 'nav-item active' : 'nav-item'}
            onClick={() => setActive(id)}>
            <Icon size={22} fill={active === id ? 'currentColor' : 'none'} />
            <span>{label}</span>
          </a>
        ))}
      </nav>

      <div className="sidebar-bottom">
        <img
          src="/sidebar-illustration.png"
          alt=""
          className="sidebar-illustration"
          onError={(e) => { e.currentTarget.style.display = 'none' }}
        />
        <p className="sidebar-slogan">
          Transformez vos réunions<br />en comptes rendus structurés
        </p>
      </div>
    </aside>
  )
}

export default Sidebar
import './Sidebar.css'
function Sidebar() {
 return (
 <aside className="sidebar">
 <div className="sidebar-logo">
 <div className="logo-icon">♪</div>
 <h2>AI Meeting<br />Assistant</h2>
 </div>
 <nav className="sidebar-nav">
 <div className="nav-item active">⌂ Accueil</div>
 <div className="nav-item">+ Nouvelle réunion</div>
 <div className="nav-item">◷ Historique</div>
 </nav>
 <p className="sidebar-slogan">
 Transformez vos réunions<br />en comptes rendus structurés
 </p>
 </aside>
 )
}
export default Sidebar
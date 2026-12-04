import './ProgressSteps.css'
const steps = [
 { num: 1, icon: '☁', title: 'Importer', text: 'Ajoutez votre fichier audio' },
 { num: 2, icon: '✦', title: 'Analyser', text: "Laissez l'IA travailler" },
 { num: 3, icon: '✓', title: 'Consulter', text: 'Découvrez le compte rendu' },
]
function ProgressSteps() {
 return (
 <section className="steps">
 {steps.map((s, i) => (
 <div className="step-wrap" key={s.num}>
 <div className="step">
 <span className="step-num">{s.num}</span>
 <span className="step-icon">{s.icon}</span>
 <div>
 <strong>{s.title}</strong>
 <small>{s.text}</small>
 </div>
 </div>
 {i < steps.length - 1 && <span className="step-arrow">→</span>}
 </div>
 ))}
 </section>
 )
}
export default ProgressSteps
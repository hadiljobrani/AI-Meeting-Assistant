import './RAGAssistant.css'
const questions = [
 'Quelles sont les décisions prises pendant la réunion ?',
 'Qui est responsable du développement ?',
 'Quels sont les délais fixés ?',
]
function RAGAssistant() {
 return (
 <section className="card rag">
 <div className="rag-head">
 <h2>✦ Assistant intelligent RAG</h2>
 <span className="badge">● IA active</span>
 </div>
 <p>Posez vos questions sur vos réunions et vos documents.</p>
 <div className="rag-body">
 <div className="bot">☺</div>
 <div className="bubble">
 Bonjour ! Je peux répondre à vos questions en utilisant le contenu
 de vos réunions et documents.
 </div>
 <div className="examples">
 <strong>Quelques exemples de questions :</strong>
 <div className="example-list">
 {questions.map((q) => (
 <div className="example" key={q}>{q}</div>
 ))}
 </div>
 </div>
 </div>
 <div className="rag-input">
 <input type="text" placeholder="Posez votre question..." />
 <button>➤</button>
 </div>
 <small>
 Les réponses sont basées sur le contenu de vos réunions et documents.
 </small>
 </section>
 )
}
export default RAGAssistant
import { useState } from 'react'
import {
  Sparkles, ChevronUp, Lightbulb, MessageCircle, Send, Info,
} from 'lucide-react'
import { askQuestion } from '../../services/api'
import './RAGAssistant.css'

const questions = [
  'Quelles sont les décisions prises pendant la réunion ?',
  'Qui est responsable du développement ?',
  'Quels sont les délais fixés ?',
]

function RAGAssistant() {
  const [question, setQuestion] = useState('')
  const [reply, setReply] = useState(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState('')
  const [open, setOpen] = useState(true)

  async function handleSubmit(e) {
    e.preventDefault()
    if (!question.trim() || loading) return
    setLoading(true)
    setError('')
    setReply(null)
    try {
      setReply(await askQuestion(question))
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  return (
    <section className="card rag">
      <div className="rag-head">
        <h2><Sparkles size={26} className="rag-sparkle" /> Assistant intelligent RAG</h2>
        <span className="badge"><span className="badge-dot" /> IA active</span>
        <button type="button" className="rag-toggle" onClick={() => setOpen(!open)}
          aria-label="Réduire ou agrandir">
          <ChevronUp size={22} className={open ? '' : 'rotated'} />
        </button>
      </div>

      {open && (
        <>
          <p className="rag-sub">Posez vos questions sur vos réunions et vos documents.</p>

          <div className="rag-body">
            <div className="rag-chat">
              <img src="/robot.png" alt="Robot assistant" className="bot-img" />
              <div className="bubble">
                {loading
                  ? 'Je cherche...'
                  : error || reply?.answer ||
                    'Bonjour ! Je peux répondre à vos questions en utilisant le contenu de vos réunions et documents.'}
                {reply?.sources?.length > 0 && (
                  <p className="sources">Sources : {reply.sources.join(' • ')}</p>
                )}
              </div>
            </div>

            <div className="examples">
              <strong><Lightbulb size={18} /> Quelques exemples de questions :</strong>
              <div className="example-list">
                {questions.map((q) => (
                  <button type="button" className="example" key={q}
                    onClick={() => setQuestion(q)}>
                    <MessageCircle size={20} />
                    <span>{q}</span>
                  </button>
                ))}
              </div>
            </div>
          </div>

          <form className="rag-input" onSubmit={handleSubmit}>
            <div className="rag-field">
              <MessageCircle size={20} />
              <input type="text" placeholder="Posez votre question..." value={question}
                onChange={(e) => setQuestion(e.target.value)} />
            </div>
            <button type="submit" className="send-btn" disabled={loading}
              aria-label="Envoyer">
              <Send size={20} />
            </button>
          </form>

          <small className="rag-note">
            <Info size={15} /> Les réponses sont basées sur le contenu de vos réunions et
            documents, avec les sources correspondantes.
          </small>
        </>
      )}
    </section>
  )
}

export default RAGAssistant
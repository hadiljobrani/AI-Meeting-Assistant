import { getPdfUrl } from '../../services/api'
import './PdfButton.css'

export default function PdfButton({ meetingId }) {
  if (!meetingId) {
    return (
      <span className="pdf-button disabled" title="Analyse ou choisis une réunion d'abord">
        Télécharger le PDF
      </span>
    )
  }
  return (
    <a className="pdf-button" href={getPdfUrl(meetingId)}>
      Télécharger le PDF
    </a>
  )
}
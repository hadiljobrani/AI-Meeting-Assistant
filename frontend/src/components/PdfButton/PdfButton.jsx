import { getPdfUrl } from '../../services/api'
import './PdfButton.css'
export default function PdfButton({ meetingId }) {
  return (
    <a className="pdf-button" href={getPdfUrl(meetingId)}>
      Télécharger le PDF
    </a>
  )
}
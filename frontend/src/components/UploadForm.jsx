import { useState } from 'react'
import { uploadMeeting } from '../api'

export default function UploadForm({ onUploaded }) {
  const [file, setFile] = useState(null)
  const [busy, setBusy] = useState(false)

  async function handleSubmit(e) {
    e.preventDefault()
    if (!file) return
    setBusy(true)
    try {
      const result = await uploadMeeting(file)
      setFile(null)
      onUploaded(result.id)
    } finally {
      setBusy(false)
    }
  }

  return (
    <form onSubmit={handleSubmit}>
      <input
        type="file"
        accept="audio/*"
        onChange={(e) => setFile(e.target.files[0])}
      />
      <button type="submit" disabled={!file || busy}>
        {busy ? 'Uploading...' : 'Upload'}
      </button>
    </form>
  )
}

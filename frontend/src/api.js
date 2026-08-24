const API_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

export async function uploadMeeting(file) {
  const formData = new FormData()
  formData.append('file', file)
  const res = await fetch(`${API_URL}/meetings`, { method: 'POST', body: formData })
  if (!res.ok) throw new Error('Upload failed')
  return res.json()
}

export async function fetchMeetings() {
  const res = await fetch(`${API_URL}/meetings`)
  if (!res.ok) throw new Error('Failed to fetch meetings')
  return res.json()
}

export async function fetchMeeting(id) {
  const res = await fetch(`${API_URL}/meetings/${id}`)
  if (!res.ok) throw new Error('Failed to fetch meeting')
  return res.json()
}

import { useEffect, useState } from 'react'
import { fetchMeeting } from '../api'

export default function MeetingDetail({ meetingId }) {
  const [meeting, setMeeting] = useState(null)

  useEffect(() => {
    if (!meetingId) return
    let cancelled = false
    let timer = null

    async function poll() {
      const data = await fetchMeeting(meetingId)
      if (cancelled) return
      setMeeting(data)
      if (data.status === 'pending' || data.status === 'processing') {
        timer = setTimeout(poll, 2500)
      }
    }
    poll()

    return () => {
      cancelled = true
      if (timer) clearTimeout(timer)
    }
  }, [meetingId])

  if (!meetingId) return <p>Select a meeting to view details.</p>
  if (!meeting) return <p>Loading...</p>

  if (meeting.status === 'pending' || meeting.status === 'processing') {
    return <p>Status: {meeting.status}...</p>
  }

  if (meeting.status === 'failed') {
    return <p className="error">Failed: {meeting.error}</p>
  }

  return (
    <div>
      <h2>{meeting.filename}</h2>

      <h3>Summary</h3>
      <p>{meeting.summary}</p>

      <h3>Key Decisions</h3>
      <ul>
        {meeting.key_decisions.map((d, i) => (
          <li key={i}>{d}</li>
        ))}
      </ul>

      <h3>Action Items</h3>
      <table>
        <thead>
          <tr>
            <th>Task</th>
            <th>Owner</th>
            <th>Due Date</th>
          </tr>
        </thead>
        <tbody>
          {meeting.action_items.map((item, i) => (
            <tr key={i}>
              <td>{item.task}</td>
              <td>{item.owner}</td>
              <td>{item.due_date}</td>
            </tr>
          ))}
        </tbody>
      </table>

      <h3>Transcript</h3>
      <div className="transcript-box">{meeting.transcript}</div>
    </div>
  )
}

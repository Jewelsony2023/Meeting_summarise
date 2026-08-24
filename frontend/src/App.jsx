import { useEffect, useState } from 'react'
import { fetchMeetings } from './api'
import UploadForm from './components/UploadForm'
import MeetingList from './components/MeetingList'
import MeetingDetail from './components/MeetingDetail'

export default function App() {
  const [meetings, setMeetings] = useState([])
  const [selectedId, setSelectedId] = useState(null)

  async function refresh() {
    setMeetings(await fetchMeetings())
  }

  useEffect(() => {
    refresh()
  }, [])

  function handleUploaded(id) {
    refresh()
    setSelectedId(id)
  }

  return (
    <div className="app">
      <aside className="sidebar">
        <h1>Meeting Summarizer</h1>
        <UploadForm onUploaded={handleUploaded} />
        <MeetingList
          meetings={meetings}
          selectedId={selectedId}
          onSelect={setSelectedId}
        />
      </aside>
      <main className="main">
        <MeetingDetail meetingId={selectedId} />
      </main>
    </div>
  )
}

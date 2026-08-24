export default function MeetingList({ meetings, selectedId, onSelect }) {
  if (!meetings.length) return <p>No meetings yet.</p>

  return (
    <ul className="meeting-list">
      {meetings.map((m) => (
        <li
          key={m.id}
          className={m.id === selectedId ? 'selected' : ''}
          onClick={() => onSelect(m.id)}
        >
          {m.filename} <span className={`badge ${m.status}`}>{m.status}</span>
        </li>
      ))}
    </ul>
  )
}

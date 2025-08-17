import React, { useState } from 'react'

export default function Chatbot() {
  const [q, setQ] = useState('')
  const [reply, setReply] = useState(null)

  async function ask(e) {
    e.preventDefault()
    if (!q.trim()) return
    // This scaffold does not provide an API for chatbot; we use a simple client-side mimic:
    const res = await fetch('/api/chatbot/ask', { method: 'POST', headers: {'content-type':'application/json'}, body: JSON.stringify({q}) })
      .catch(() => null)
    if (res && res.ok) {
      const data = await res.json()
      setReply(data.reply)
    } else {
      // fallback: local simple rules (mirrors backend.chatbot)
      const L = q.toLowerCase()
      if (L.includes('exam') || L.includes('date')) setReply('Mid-sem exams usually start in September. Check department notices.')
      else if (L.includes('library')) setReply('Library is open 9 AM - 7 PM.')
      else setReply("Sorry, I don't know that yet.")
    }
    setQ('')
  }

  return (
    <div style={{ border: '1px solid #eee', padding: 12, marginTop: 12 }}>
      <h4>Campus Bot</h4>
      <form onSubmit={ask}>
        <input value={q} onChange={e => setQ(e.target.value)} placeholder="Ask about exams, library..." />
        <button type="submit">Ask</button>
      </form>
      {reply && <div style={{ marginTop: 8, padding: 8, background: '#fafafa' }}>{reply}</div>}
    </div>
  )
}

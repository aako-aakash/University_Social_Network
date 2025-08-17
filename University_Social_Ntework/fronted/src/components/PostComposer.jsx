import React, { useState } from 'react'
import { createPost } from '../services/api'

export default function PostComposer({ token, onPosted }) {
  const [content, setContent] = useState('')

  async function submit(e) {
    e.preventDefault()
    if (!content.trim()) return alert('Write something')
    try {
      await createPost(token, { content })
      setContent('')
      if (onPosted) onPosted()
    } catch (err) {
      alert(err?.response?.data?.error || 'Could not post')
    }
  }

  return (
    <form onSubmit={submit} style={{ marginBottom: 20 }}>
      <textarea value={content} onChange={e => setContent(e.target.value)} placeholder="Share with your campus..." rows={4} style={{ width: '100%' }} />
      <div style={{ marginTop: 8 }}>
        <button type="submit">Post</button>
      </div>
    </form>
  )
}

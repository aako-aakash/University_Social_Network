import React, { useEffect, useState } from 'react'
import { getFeed } from '../services/api'

export default function Feed({ token }) {
  const [posts, setPosts] = useState([])

  useEffect(() => {
    if (!token) return
    getFeed(token).then(res => setPosts(res.data)).catch(console.error)
  }, [token])

  return (
    <div>
      <h3>Feed</h3>
      {posts.length === 0 ? <div>No posts yet</div> : posts.map(p => (
        <div key={p.id} style={{ border: '1px solid #eee', padding: 12, marginBottom: 8 }}>
          <div style={{ fontWeight: 600 }}>{p.author.name}</div>
          <div style={{ color: p.is_spam ? '#b00' : '#000' }}>{p.content}</div>
          <div style={{ fontSize: 12, color: '#666' }}>{new Date(p.created_at).toLocaleString()}</div>
        </div>
      ))}
    </div>
  )
}

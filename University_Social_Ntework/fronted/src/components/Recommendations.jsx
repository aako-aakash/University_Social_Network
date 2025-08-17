import React, { useEffect, useState } from 'react'
import { getRecommendations, getGroupRecommendations } from '../services/api'

export default function Recommendations({ token }) {
  const [friends, setFriends] = useState([])
  const [groups, setGroups] = useState([])

  useEffect(() => {
    if (!token) return
    getRecommendations(token).then(r => setFriends(r.data.friends || [])).catch(console.error)
    getGroupRecommendations(token).then(r => setGroups(r.data.groups || [])).catch(console.error)
  }, [token])

  return (
    <div style={{ border: '1px solid #eee', padding: 12 }}>
      <h4>Recommended friends</h4>
      {friends.map(f => <div key={f.id}>{f.name} — {f.score.toFixed(2)}</div>)}
      <h4 style={{ marginTop: 12 }}>Recommended groups</h4>
      {groups.map(g => <div key={g.id}>{g.name} — {g.score.toFixed(2)}</div>)}
    </div>
  )
}

import React, { useEffect, useState } from 'react'
import Login from './components/Login'
import Register from './components/Register'
import Feed from './components/Feed'
import PostComposer from './components/PostComposer'
import Recommendations from './components/Recommendations'
import Chatbot from './components/Chatbot'

export default function App() {
  const [token, setToken] = useState(localStorage.getItem('token'))
  const [user, setUser] = useState(JSON.parse(localStorage.getItem('user') || 'null'))

  useEffect(() => {
    if (!token) return
    // no user refresh logic for simplicity
  }, [token])

  function onLogin(data) {
    localStorage.setItem('token', data.token)
    localStorage.setItem('user', JSON.stringify(data.user))
    setToken(data.token)
    setUser(data.user)
  }

  function onLogout() {
    localStorage.removeItem('token')
    localStorage.removeItem('user')
    setToken(null)
    setUser(null)
  }

  return (
    <div style={{ padding: 20, fontFamily: 'system-ui, sans-serif' }}>
      <header style={{ display:'flex', justifyContent:'space-between', alignItems:'center'}}>
        <h2>AI University Social</h2>
        <div>
          {user ? (
            <div>
              <span style={{ marginRight: 10 }}>Hi, {user.name}</span>
              <button onClick={onLogout}>Logout</button>
            </div>
          ) : null}
        </div>
      </header>

      {!token ? (
        <div style={{ display: 'flex', gap: 20, marginTop: 20 }}>
          <Login onLogin={onLogin} />
          <Register onLogin={onLogin} />
        </div>
      ) : (
        <div style={{ display: 'grid', gridTemplateColumns: '2fr 1fr', gap: 20, marginTop: 20 }}>
          <div>
            <PostComposer token={token} onPosted={() => window.location.reload()} />
            <Feed token={token} />
          </div>
          <aside>
            <Recommendations token={token} />
            <Chatbot token={token} />
          </aside>
        </div>
      )}
    </div>
  )
}

import React, { useState } from 'react'
import { login } from '../services/api'

export default function Login({ onLogin }) {
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  async function submit(e) {
    e.preventDefault()
    try {
      const res = await login({ email, password })
      onLogin(res.data)
    } catch (err) {
      alert(err?.response?.data?.error || 'Login failed')
    }
  }

  return (
    <form onSubmit={submit} style={{ border: '1px solid #ddd', padding: 12, width: 320 }}>
      <h3>Login</h3>
      <input placeholder="Email" value={email} onChange={e => setEmail(e.target.value)} />
      <br />
      <input placeholder="Password" type="password" value={password} onChange={e => setPassword(e.target.value)} />
      <br />
      <button type="submit">Login</button>
    </form>
  )
}

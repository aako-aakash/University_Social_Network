import React, { useState } from 'react'
import { register } from '../services/api'

export default function Register({ onLogin }) {
  const [name, setName] = useState('')
  const [email, setEmail] = useState('')
  const [password, setPassword] = useState('')

  async function submit(e) {
    e.preventDefault()
    try {
      const res = await register({ name, email, password })
      onLogin(res.data)
    } catch (err) {
      alert(err?.response?.data?.error || 'Register failed')
    }
  }

  return (
    <form onSubmit={submit} style={{ border: '1px solid #ddd', padding: 12, width: 320 }}>
      <h3>Register</h3>
      <input placeholder="Name" value={name} onChange={e => setName(e.target.value)} />
      <br />
      <input placeholder="Email" value={email} onChange={e => setEmail(e.target.value)} />
      <br />
      <input placeholder="Password" type="password" value={password} onChange={e => setPassword(e.target.value)} />
      <br />
      <button type="submit">Create account</button>
    </form>
  )
}

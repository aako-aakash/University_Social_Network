import axios from 'axios'

const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:5000/api'
const instance = axios.create({ baseURL: API_BASE })

export function authHeaders(token) {
  return { headers: { Authorization: `Bearer ${token}` } }
}

export const register = (payload) => instance.post('/auth/register', payload)
export const login = (payload) => instance.post('/auth/login', payload)
export const getFeed = (token) => instance.get('/feed', authHeaders(token))
export const createPost = (token, payload) => instance.post('/posts', payload, authHeaders(token))
export const getRecommendations = (token) => instance.get('/recommend/profile', authHeaders(token))
export const getGroupRecommendations = (token) => instance.get('/recommend/groups', authHeaders(token))
export const adminStats = () => instance.get('/admin/stats') // unprotected in scaffold

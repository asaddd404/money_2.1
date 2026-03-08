import { api } from './api'
import type { User } from '@/types'

export interface LoginPayload {
  email: string
  password: string
}

export interface RegisterPayload {
  email: string
  password: string
  full_name: string
  role?: string
}

export const authService = {
  async login(payload: LoginPayload) {
    const { data } = await api.post('/api/v1/auth/login', payload)
    return data
  },

  async register(payload: RegisterPayload) {
    const { data } = await api.post('/api/v1/auth/register', payload)
    return data
  },

  async refresh(refreshToken: string) {
    const { data } = await api.post('/api/v1/auth/refresh', {
      refresh_token: refreshToken,
    })
    return data
  },

  async logout(refreshToken: string) {
    await api.post('/api/v1/auth/logout', { refresh_token: refreshToken })
  },

  async me(): Promise<User> {
    const { data } = await api.get('/api/v1/auth/me')
    return data
  },
}

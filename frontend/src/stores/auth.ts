import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { authService } from '@/services/auth'
import type { User } from '@/types'

export const useAuthStore = defineStore('auth', () => {
  const user = ref<User | null>(null)
  const loading = ref(false)

  const isAuthenticated = computed(() => !!user.value)
  const role = computed(() => user.value?.role ?? null)
  const isStudent = computed(() => role.value === 'student')
  const isTeacher = computed(() => role.value === 'teacher')
  const isManager = computed(() => role.value === 'manager')
  const isAdmin = computed(() => role.value === 'admin')

  async function init() {
    const token = localStorage.getItem('access_token')
    if (!token) return
    loading.value = true
    try {
      user.value = await authService.me()
    } catch {
      logout()
    } finally {
      loading.value = false
    }
  }

  function setUser(u: User | null) {
    user.value = u
  }

  function setTokens(access: string, refresh: string) {
    localStorage.setItem('access_token', access)
    localStorage.setItem('refresh_token', refresh)
  }

  function logout() {
    const refreshToken = localStorage.getItem('refresh_token')
    if (refreshToken) {
      authService.logout(refreshToken).catch(() => {})
    }
    localStorage.removeItem('access_token')
    localStorage.removeItem('refresh_token')
    user.value = null
  }

  return {
    user,
    loading,
    isAuthenticated,
    role,
    isStudent,
    isTeacher,
    isManager,
    isAdmin,
    init,
    setUser,
    setTokens,
    logout,
  }
})

<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-slate-800">Create User Account</h1>
      <p class="text-sm text-slate-500 mt-1">Create accounts for teachers, managers, or admins</p>
    </div>

    <div class="grid gap-6 lg:grid-cols-2">
      <!-- Form -->
      <div class="rounded-2xl bg-white border border-slate-100 shadow-sm p-6">
        <h2 class="text-base font-semibold text-slate-800 mb-5">New Staff Account</h2>

        <form @submit.prevent="submit" class="space-y-4">
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Full Name *</label>
            <input v-model="form.full_name" required placeholder="e.g. John Smith" class="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 transition" />
          </div>

          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Email *</label>
            <input v-model="form.email" type="email" required placeholder="teacher@edunation.com" class="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 transition" />
          </div>

          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Password *</label>
            <div class="relative">
              <input
                v-model="form.password"
                :type="showPassword ? 'text' : 'password'"
                required
                minlength="8"
                placeholder="At least 8 characters"
                class="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 transition pr-10"
              />
              <button type="button" @click="showPassword = !showPassword" class="absolute right-3 top-1/2 -translate-y-1/2 text-slate-400 hover:text-slate-600">
                <svg v-if="!showPassword" class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M2.036 12.322a1.012 1.012 0 010-.639C3.423 7.51 7.36 4.5 12 4.5c4.638 0 8.573 3.007 9.963 7.178.07.207.07.431 0 .639C20.577 16.49 16.64 19.5 12 19.5c-4.638 0-8.573-3.007-9.963-7.178z"/><path stroke-linecap="round" stroke-linejoin="round" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z"/></svg>
                <svg v-else class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M3.98 8.223A10.477 10.477 0 001.934 12C3.226 16.338 7.244 19.5 12 19.5c.993 0 1.953-.138 2.863-.395M6.228 6.228A10.45 10.45 0 0112 4.5c4.756 0 8.773 3.162 10.065 7.498a10.523 10.523 0 01-4.293 5.774M6.228 6.228L3 3m3.228 3.228l3.65 3.65m7.894 7.894L21 21m-3.228-3.228l-3.65-3.65m0 0a3 3 0 10-4.243-4.243m4.242 4.242L9.88 9.88"/></svg>
              </button>
            </div>
            <button type="button" @click="generatePassword" class="mt-1.5 text-xs text-violet-600 hover:text-violet-700 font-medium">
              Generate strong password
            </button>
          </div>

          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Role *</label>
            <div class="grid grid-cols-3 gap-2">
              <button
                v-for="r in roles"
                :key="r.value"
                type="button"
                @click="form.role = r.value"
                :class="form.role === r.value ? 'border-violet-500 bg-violet-50 text-violet-700' : 'border-slate-200 text-slate-600 hover:border-violet-300'"
                class="rounded-xl border p-3 text-center transition"
              >
                <div class="text-xl mb-1">{{ r.icon }}</div>
                <div class="text-xs font-semibold">{{ r.label }}</div>
              </button>
            </div>
          </div>

          <div v-if="error" class="rounded-xl bg-red-50 border border-red-100 px-3 py-2.5 text-sm text-red-600">{{ error }}</div>
          <div v-if="success" class="rounded-xl bg-green-50 border border-green-100 px-3 py-2.5 text-sm text-green-700">
            ✅ Account created! Share credentials with the user.
          </div>

          <button type="submit" :disabled="loading" class="w-full rounded-xl bg-violet-600 py-3 text-sm font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60">
            {{ loading ? 'Creating...' : 'Create Account' }}
          </button>
        </form>
      </div>

      <!-- Recent created accounts -->
      <div class="rounded-2xl bg-white border border-slate-100 shadow-sm p-6">
        <h2 class="text-base font-semibold text-slate-800 mb-4">Recently Created</h2>

        <div v-if="created.length === 0" class="py-8 text-center text-slate-400 text-sm">
          No accounts created yet in this session
        </div>

        <div v-else class="space-y-3">
          <div v-for="u in created" :key="u.id" class="rounded-xl bg-slate-50 p-4">
            <div class="flex items-center justify-between mb-2">
              <div class="flex items-center gap-2">
                <div class="flex h-8 w-8 items-center justify-center rounded-full bg-violet-100 text-violet-600 font-bold text-xs">
                  {{ u.full_name[0].toUpperCase() }}
                </div>
                <div>
                  <p class="text-sm font-semibold text-slate-800">{{ u.full_name }}</p>
                  <p class="text-xs text-slate-400">{{ u.email }}</p>
                </div>
              </div>
              <span :class="roleClass(u.role)" class="rounded-full px-2.5 py-1 text-xs font-semibold">{{ u.role }}</span>
            </div>
            <div class="rounded-lg bg-white border border-slate-200 px-3 py-2 flex items-center justify-between">
              <span class="text-xs text-slate-500 font-mono">{{ u.tempPassword }}</span>
              <button @click="copyPassword(u.tempPassword)" class="text-xs text-violet-600 hover:text-violet-700 font-medium ml-2">Copy</button>
            </div>
          </div>
        </div>

        <p class="mt-4 text-xs text-slate-400 text-center">⚠️ Passwords shown only once. Share them securely.</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { api } from '@/services/api'

interface CreatedUser {
  id: number
  full_name: string
  email: string
  role: string
  tempPassword: string
}

const form = ref({ full_name: '', email: '', password: '', role: 'teacher' })
const loading = ref(false)
const error = ref('')
const success = ref(false)
const showPassword = ref(false)
const created = ref<CreatedUser[]>([])

const roles = [
  { value: 'teacher', label: 'Teacher', icon: '👨‍🏫' },
  { value: 'manager', label: 'Manager', icon: '👔' },
  { value: 'admin', label: 'Admin', icon: '🛡️' },
]

function roleClass(r: string) {
  const map: Record<string, string> = {
    admin: 'bg-red-100 text-red-700',
    manager: 'bg-violet-100 text-violet-700',
    teacher: 'bg-blue-100 text-blue-700',
  }
  return map[r] || 'bg-slate-100 text-slate-500'
}

function generatePassword() {
  const chars = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$'
  form.value.password = Array.from({ length: 12 }, () => chars[Math.floor(Math.random() * chars.length)]).join('')
  showPassword.value = true
}

async function copyPassword(pwd: string) {
  await navigator.clipboard.writeText(pwd)
}

async function submit() {
  error.value = ''
  success.value = false
  loading.value = true
  try {
    const tempPwd = form.value.password
    const { data } = await api.post('/api/v1/auth/create-user', form.value)
    created.value.unshift({ ...data, tempPassword: tempPwd })
    success.value = true
    form.value = { full_name: '', email: '', password: '', role: 'teacher' }
  } catch (e: any) {
    error.value = e?.response?.data?.detail || 'Failed to create account'
  } finally {
    loading.value = false
  }
}
</script>

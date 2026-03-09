<template>
  <div class="min-h-screen bg-gradient-to-br from-violet-50 to-slate-100 flex items-center justify-center p-4">
    <div class="w-full max-w-md">
      <!-- Logo -->
      <div class="text-center mb-8">
        <div class="inline-flex items-center justify-center h-14 w-14 rounded-2xl bg-violet-600 text-white text-2xl mb-3 shadow-lg">🎓</div>
        <h1 class="text-2xl font-bold text-slate-800">EduNation Academy</h1>
        <p class="text-slate-500 text-sm mt-1">Create your student account</p>
      </div>

      <div class="rounded-2xl bg-white shadow-xl border border-slate-100 p-8">
        <h2 class="text-xl font-bold text-slate-800 mb-6">Sign Up</h2>

        <form @submit.prevent="submit" class="space-y-4">
          <!-- Full Name -->
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Full Name *</label>
            <input
              v-model="form.full_name"
              required
              placeholder="Your full name"
              class="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 transition"
            />
          </div>

          <!-- Email -->
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Email *</label>
            <input
              v-model="form.email"
              type="email"
              required
              placeholder="you@example.com"
              class="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 transition"
            />
          </div>

          <!-- Password -->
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
          </div>

          <!-- Group (optional) -->
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">
              Join a Group
              <span class="text-slate-400 font-normal">(optional)</span>
            </label>
            <select
              v-model="form.group_id"
              class="w-full rounded-xl border border-slate-200 px-3 py-2.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 transition bg-white"
            >
              <option :value="null">— Select a group —</option>
              <option v-for="g in groups" :key="g.id" :value="g.id">
                {{ g.name }} {{ g.teacher_name ? `(${g.teacher_name})` : '' }}
              </option>
            </select>
            <p class="text-xs text-slate-400 mt-1">Your teacher will approve your request</p>
          </div>

          <!-- Error -->
          <div v-if="error" class="rounded-xl bg-red-50 border border-red-100 px-3 py-2.5 text-sm text-red-600">
            {{ error }}
          </div>

          <!-- Submit -->
          <button
            type="submit"
            :disabled="loading"
            class="w-full rounded-xl bg-violet-600 py-3 text-sm font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60 mt-2"
          >
            {{ loading ? 'Creating account...' : 'Create Account' }}
          </button>
        </form>

        <p class="mt-6 text-center text-sm text-slate-500">
          Already have an account?
          <router-link to="/login" class="font-semibold text-violet-600 hover:text-violet-700">Sign In</router-link>
        </p>
      </div>

      <p class="text-center text-xs text-slate-400 mt-4">
        By registering you agree to our Terms of Service
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { api } from '@/services/api'
import { useAuthStore } from '@/stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const form = ref({
  full_name: '',
  email: '',
  password: '',
  group_id: null as number | null,
})

const loading = ref(false)
const error = ref('')
const showPassword = ref(false)
const groups = ref<{ id: number; name: string; teacher_name?: string }[]>([])

async function loadGroups() {
  try {
    const { data } = await api.get('/api/v1/groups/public')
    groups.value = data || []
  } catch {
    // groups are optional, ignore error
  }
}

async function submit() {
  error.value = ''
  loading.value = true
  try {
    const payload: any = {
      full_name: form.value.full_name,
      email: form.value.email,
      password: form.value.password,
    }
    if (form.value.group_id) {
      payload.group_id = form.value.group_id
    }

    const { data } = await api.post('/api/v1/auth/register', payload)
    authStore.setTokens(data.access_token, data.refresh_token)
    authStore.setUser(data.user)
    router.push('/app')
  } catch (e: any) {
    error.value = e?.response?.data?.detail || 'Registration failed. Please try again.'
  } finally {
    loading.value = false
  }
}

onMounted(loadGroups)
</script>

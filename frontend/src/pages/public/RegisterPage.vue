<template>
  <div class="flex min-h-screen items-center justify-center bg-gradient-to-br from-primary/5 to-accent/5 px-4 py-12">
    <div class="w-full max-w-md rounded-2xl border bg-white p-8 shadow-soft">
      <div class="text-center">
        <h1 class="text-2xl font-bold text-primary">EduNation Academy</h1>
        <h2 class="mt-2 text-lg font-semibold text-text-main">Get Started</h2>
        <p class="mt-1 text-sm text-text-secondary">Create your account</p>
      </div>
      <form class="mt-8 space-y-6" @submit.prevent="handleRegister">
        <Input
          v-model="fullName"
          label="Full Name"
          placeholder="John Doe"
          :error="errors.full_name"
          required
        />
        <Input
          v-model="email"
          label="Email"
          type="email"
          placeholder="you@example.com"
          :error="errors.email"
          required
        />
        <Input
          v-model="password"
          label="Password"
          type="password"
          placeholder="Min 8 characters"
          :error="errors.password"
          required
        />
        <div>
          <label class="mb-1.5 block text-sm font-medium text-text-main">Role</label>
          <select
            v-model="role"
            class="w-full rounded-xl border border-gray-300 px-4 py-2.5 focus:border-primary focus:ring-2 focus:ring-primary/20 outline-none"
          >
            <option value="student">Student</option>
            <option value="teacher">Teacher</option>
          </select>
        </div>
        <p v-if="errors.general" class="text-sm text-red-500">{{ errors.general }}</p>
        <Button type="submit" :loading="loading" class="w-full">
          Create Account
        </Button>
      </form>
      <p class="mt-6 text-center text-sm text-text-secondary">
        Already have an account?
        <router-link to="/login" class="font-semibold text-primary hover:underline">
          Sign In
        </router-link>
      </p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import { authService } from '@/services/auth'
import { useAuthStore } from '@/stores/auth'
import { useToast } from '@/composables/useToast'
import Input from '@/components/ui/Input.vue'
import Button from '@/components/ui/Button.vue'

const router = useRouter()
const authStore = useAuthStore()
const toast = useToast()

const fullName = ref('')
const email = ref('')
const password = ref('')
const role = ref('student')
const loading = ref(false)
const errors = reactive<Record<string, string>>({})

async function handleRegister() {
  errors.general = ''
  if (!fullName.value || !email.value || !password.value) {
    errors.general = 'Please fill in all fields'
    return
  }
  if (password.value.length < 8) {
    errors.password = 'Password must be at least 8 characters'
    return
  }
  loading.value = true
  try {
    const data = await authService.register({
      full_name: fullName.value,
      email: email.value,
      password: password.value,
      role: role.value,
    })
    authStore.setTokens(data.access_token, data.refresh_token)
    authStore.setUser(data.user)
    toast.success('Account created!')
    router.push('/app')
  } catch (e: any) {
    errors.general = e.response?.data?.detail || 'Registration failed'
  } finally {
    loading.value = false
  }
}
</script>

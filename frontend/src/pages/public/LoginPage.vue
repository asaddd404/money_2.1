<template>
  <div class="flex min-h-screen items-center justify-center bg-gradient-to-br from-primary/5 to-accent/5 px-4">
    <div class="w-full max-w-md rounded-2xl border bg-white p-8 shadow-soft">
      <div class="text-center">
        <h1 class="text-2xl font-bold text-primary">EduNation Academy</h1>
        <h2 class="mt-2 text-lg font-semibold text-text-main">Sign In</h2>
        <p class="mt-1 text-sm text-text-secondary">Enter your credentials</p>
      </div>
      <form class="mt-8 space-y-6" @submit.prevent="handleLogin">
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
          placeholder="••••••••"
          :error="errors.password"
          required
        />
        <p v-if="errors.general" class="text-sm text-red-500">{{ errors.general }}</p>
        <Button type="submit" :loading="loading" class="w-full">
          Sign In
        </Button>
      </form>
      <p class="mt-6 text-center text-sm text-text-secondary">
        Don't have an account?
        <router-link to="/register" class="font-semibold text-primary hover:underline">
          Get Started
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

const email = ref('')
const password = ref('')
const loading = ref(false)
const errors = reactive<Record<string, string>>({})

async function handleLogin() {
  errors.general = ''
  errors.email = ''
  errors.password = ''
  if (!email.value || !password.value) {
    errors.general = 'Please fill in all fields'
    return
  }
  loading.value = true
  try {
    const data = await authService.login({ email: email.value, password: password.value })
    authStore.setTokens(data.access_token, data.refresh_token)
    authStore.setUser(await authService.me())
    toast.success('Welcome back!')
    router.push('/app')
  } catch (e: any) {
    errors.general = e.response?.data?.detail || 'Invalid email or password'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Dashboard</h1>
    <p class="mt-1 text-text-secondary">Welcome, {{ authStore.user?.full_name }}</p>
    <div class="mt-8">
      <router-view />
    </div>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
</script>

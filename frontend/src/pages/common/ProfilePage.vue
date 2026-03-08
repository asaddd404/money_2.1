<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Profile</h1>
    <div class="mt-6 max-w-xl rounded-2xl border bg-white p-6 shadow-soft">
      <div class="space-y-4">
        <p><span class="font-medium text-text-secondary">Email:</span> {{ authStore.user?.email }}</p>
        <p><span class="font-medium text-text-secondary">Name:</span> {{ authStore.user?.full_name }}</p>
        <p><span class="font-medium text-text-secondary">Role:</span> {{ authStore.user?.role }}</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '@/stores/auth'

const authStore = useAuthStore()
</script>

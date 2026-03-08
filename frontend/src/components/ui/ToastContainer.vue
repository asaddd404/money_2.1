<template>
  <div
    v-if="toasts.length"
    class="fixed bottom-4 right-4 z-50 space-y-2"
  >
    <div
      v-for="t in toasts"
      :key="t.id"
      :class="[
        'rounded-xl px-4 py-3 shadow-lg',
        t.type === 'success' && 'bg-accent text-white',
        t.type === 'error' && 'bg-red-500 text-white',
        t.type === 'info' && 'bg-primary text-white',
      ]"
    >
      {{ t.message }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { useToast } from '@/composables/useToast'

const { toasts } = useToast()
</script>

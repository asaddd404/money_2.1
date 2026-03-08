<template>
  <header class="sticky top-0 z-30 flex h-16 items-center justify-between border-b bg-white px-4 shadow-sm">
    <button
      class="rounded-lg p-2 hover:bg-gray-100 lg:hidden"
      @click="$emit('toggle-sidebar')"
    >
      <Bars3Icon class="h-6 w-6" />
    </button>
    <div class="flex flex-1 items-center justify-end gap-4">
      <span class="text-sm text-text-secondary">{{ authStore.user?.full_name }}</span>
      <span
        class="rounded-full bg-primary/10 px-3 py-1 text-xs font-medium text-primary"
      >
        {{ authStore.role }}
      </span>
      <button
        class="rounded-lg p-2 text-text-secondary hover:bg-gray-100 hover:text-text-main"
        @click="handleLogout"
      >
        <ArrowRightOnRectangleIcon class="h-5 w-5" />
      </button>
    </div>
  </header>
</template>

<script setup lang="ts">
import { useAuthStore } from '@/stores/auth'
import { useRouter } from 'vue-router'
import { Bars3Icon, ArrowRightOnRectangleIcon } from '@heroicons/vue/24/outline'

defineEmits<{ (e: 'toggle-sidebar'): void }>()

const authStore = useAuthStore()
const router = useRouter()

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Teacher Dashboard</h1>
    <div class="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
      <StatCard title="My Groups" :value="groupCount" :icon="UsersIcon" />
      <StatCard title="Pending Enrollments" :value="pendingCount" :icon="UserPlusIcon" variant="accent" />
    </div>
    <div class="mt-8 rounded-2xl border bg-white p-6 shadow-soft">
      <h2 class="font-semibold">Quick Actions</h2>
      <div class="mt-4 flex gap-4">
        <router-link
          to="/app/teacher/enrollments"
          class="rounded-xl bg-primary px-4 py-2 font-medium text-white hover:bg-primary-dark"
        >
          Review Enrollments
        </router-link>
        <router-link
          to="/app/teacher/award"
          class="rounded-xl bg-accent px-4 py-2 font-medium text-white hover:bg-accent-light"
        >
          Award Coins
        </router-link>
      </div>
    </div>
    <div v-if="loading" class="py-12">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import StatCard from '@/components/ui/StatCard.vue'
import Loader from '@/components/ui/Loader.vue'
import { UsersIcon, UserPlusIcon } from '@heroicons/vue/24/outline'

const groupCount = ref(0)
const pendingCount = ref(0)
const loading = ref(true)

onMounted(async () => {
  try {
    const [g, e] = await Promise.all([
      api.get('/api/v1/groups').then((r) => r.data.items?.length ?? 0),
      api.get('/api/v1/enrollments').then((r) => (r.data || []).filter((x: any) => x.status === 'pending').length),
    ])
    groupCount.value = g
    pendingCount.value = e
  } finally {
    loading.value = false
  }
})
</script>

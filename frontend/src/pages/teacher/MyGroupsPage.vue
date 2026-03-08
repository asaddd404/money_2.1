<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">My Groups</h1>
    <div class="mt-6 space-y-4">
      <div
        v-for="g in groups"
        :key="g.id"
        class="rounded-2xl border bg-white p-6 shadow-soft"
      >
        <h3 class="font-semibold text-text-main">{{ g.name }}</h3>
        <p class="mt-1 text-sm text-text-secondary">{{ g.description || 'No description' }}</p>
        <p class="mt-2 text-sm">Students: {{ g.student_count ?? 0 }}</p>
      </div>
    </div>
    <EmptyState v-if="!loading && groups.length === 0" title="No groups" description="Create a group to get started" />
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import EmptyState from '@/components/ui/EmptyState.vue'
import Loader from '@/components/ui/Loader.vue'

const groups = ref<any[]>([])
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/groups?page_size=50')
    groups.value = data.items || []
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Audit Logs</h1>
    <div class="mt-6 overflow-x-auto rounded-2xl border bg-white">
      <table class="w-full">
        <thead class="border-b bg-gray-50">
          <tr>
            <th class="px-4 py-3 text-left text-sm font-medium">ID</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Action</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Resource</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Date</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="a in logs" :key="a.id" class="border-b">
            <td class="px-4 py-3">{{ a.id }}</td>
            <td class="px-4 py-3">{{ a.action }}</td>
            <td class="px-4 py-3">{{ a.resource_type }} #{{ a.resource_id }}</td>
            <td class="px-4 py-3">{{ formatDate(a.created_at) }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <EmptyState v-if="!loading && logs.length === 0" title="No audit logs" />
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import Loader from '@/components/ui/Loader.vue'
import EmptyState from '@/components/ui/EmptyState.vue'

const logs = ref<any[]>([])
const loading = ref(true)

function formatDate(s: string) {
  return new Date(s).toLocaleString()
}

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/audit?page_size=50')
    logs.value = data.items || []
  } finally {
    loading.value = false
  }
})
</script>

<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Users Management</h1>
    <div class="mt-6 overflow-x-auto rounded-2xl border bg-white">
      <table class="w-full">
        <thead class="border-b bg-gray-50">
          <tr>
            <th class="px-4 py-3 text-left text-sm font-medium">ID</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Name</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Email</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Role</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="u in users" :key="u.id" class="border-b">
            <td class="px-4 py-3">{{ u.id }}</td>
            <td class="px-4 py-3">{{ u.full_name }}</td>
            <td class="px-4 py-3">{{ u.email }}</td>
            <td class="px-4 py-3">{{ u.role }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import Loader from '@/components/ui/Loader.vue'

const users = ref<any[]>([])
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/users?page_size=100')
    users.value = data.items || []
  } finally {
    loading.value = false
  }
})
</script>

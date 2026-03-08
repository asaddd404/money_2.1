<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Groups Management</h1>
    <div class="mt-6 overflow-x-auto rounded-2xl border bg-white">
      <table class="w-full">
        <thead class="border-b bg-gray-50">
          <tr>
            <th class="px-4 py-3 text-left text-sm font-medium">ID</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Name</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Teacher</th>
            <th class="px-4 py-3 text-left text-sm font-medium">Students</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="g in groups" :key="g.id" class="border-b">
            <td class="px-4 py-3">{{ g.id }}</td>
            <td class="px-4 py-3">{{ g.name }}</td>
            <td class="px-4 py-3">{{ g.teacher_name }}</td>
            <td class="px-4 py-3">{{ g.student_count ?? 0 }}</td>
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

const groups = ref<any[]>([])
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/groups?page_size=100')
    groups.value = data.items || []
  } finally {
    loading.value = false
  }
})
</script>

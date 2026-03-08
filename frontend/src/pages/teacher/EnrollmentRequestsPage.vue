<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Enrollment Requests</h1>
    <div class="mt-6 space-y-4">
      <div
        v-for="e in enrollments"
        :key="e.id"
        class="rounded-2xl border bg-white p-6 shadow-soft"
      >
        <div class="flex items-center justify-between">
          <div>
            <h3 class="font-semibold">{{ e.student_name }}</h3>
            <p class="text-sm text-text-secondary">{{ e.group_name }}</p>
          </div>
          <div class="flex gap-2">
            <button
              class="rounded-xl bg-accent px-4 py-2 text-sm font-medium text-white hover:bg-accent-light"
              @click="approve(e.id)"
            >
              Approve
            </button>
            <button
              class="rounded-xl bg-red-500 px-4 py-2 text-sm font-medium text-white hover:bg-red-600"
              @click="reject(e.id)"
            >
              Reject
            </button>
          </div>
        </div>
      </div>
    </div>
    <EmptyState v-if="!loading && enrollments.length === 0" title="No pending requests" />
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import { useToast } from '@/composables/useToast'
import EmptyState from '@/components/ui/EmptyState.vue'
import Loader from '@/components/ui/Loader.vue'

const enrollments = ref<any[]>([])
const loading = ref(true)
const toast = useToast()

async function load() {
  try {
    const { data } = await api.get('/api/v1/enrollments')
    enrollments.value = (data || []).filter((x: any) => x.status === 'pending')
  } finally {
    loading.value = false
  }
}

async function approve(id: number) {
  try {
    await api.post(`/api/v1/enrollments/approve/${id}`)
    enrollments.value = enrollments.value.filter((e) => e.id !== id)
    toast.success('Enrollment approved')
  } catch {
    toast.error('Failed to approve')
  }
}

async function reject(id: number) {
  try {
    await api.post(`/api/v1/enrollments/reject/${id}`)
    enrollments.value = enrollments.value.filter((e) => e.id !== id)
    toast.success('Enrollment rejected')
  } catch {
    toast.error('Failed to reject')
  }
}

onMounted(load)
</script>

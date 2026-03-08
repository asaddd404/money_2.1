<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Orders Management</h1>
    <div class="mt-6 space-y-4">
      <div
        v-for="o in orders"
        :key="o.id"
        class="rounded-2xl border bg-white p-6 shadow-soft"
      >
        <div class="flex justify-between">
          <span class="font-medium">Order #{{ o.id }}</span>
          <Badge :variant="o.status === 'pending' ? 'warning' : o.status === 'completed' ? 'success' : 'gray'">
            {{ o.status }}
          </Badge>
        </div>
        <p class="mt-2 text-text-secondary">Total: {{ o.total_amount }} coins</p>
        <div v-if="o.status === 'pending'" class="mt-4 flex gap-2">
          <button
            class="rounded-xl bg-accent px-4 py-2 text-sm font-medium text-white"
            @click="complete(o.id)"
          >
            Complete
          </button>
          <button
            class="rounded-xl bg-red-500 px-4 py-2 text-sm font-medium text-white"
            @click="reject(o.id)"
          >
            Reject
          </button>
        </div>
      </div>
    </div>
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import { useToast } from '@/composables/useToast'
import Badge from '@/components/ui/Badge.vue'
import Loader from '@/components/ui/Loader.vue'

const orders = ref<any[]>([])
const loading = ref(true)
const toast = useToast()

async function load() {
  try {
    const { data } = await api.get('/api/v1/orders/all?page_size=50')
    orders.value = data || []
  } finally {
    loading.value = false
  }
}

async function complete(id: number) {
  try {
    await api.post(`/api/v1/orders/${id}/complete`)
    toast.success('Order completed')
    load()
  } catch {
    toast.error('Failed')
  }
}

async function reject(id: number) {
  try {
    await api.post(`/api/v1/orders/${id}/reject`)
    toast.success('Order rejected')
    load()
  } catch {
    toast.error('Failed')
  }
}

onMounted(load)
</script>

<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">My Orders</h1>
    <div class="mt-6 space-y-4">
      <div
        v-for="o in orders"
        :key="o.id"
        class="rounded-2xl border bg-white p-6 shadow-soft"
      >
        <div class="flex justify-between">
          <span class="font-medium">Order #{{ o.id }}</span>
          <Badge :variant="statusVariant(o.status)">{{ o.status }}</Badge>
        </div>
        <p class="mt-2 text-text-secondary">Total: {{ o.total_amount }} coins</p>
        <p class="text-sm text-text-secondary">{{ formatDate(o.created_at) }}</p>
      </div>
    </div>
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
    <EmptyState v-else-if="orders.length === 0" title="No orders" description="Place an order from the shop" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import Badge from '@/components/ui/Badge.vue'
import Loader from '@/components/ui/Loader.vue'
import EmptyState from '@/components/ui/EmptyState.vue'

const orders = ref<any[]>([])
const loading = ref(true)

function formatDate(s: string) {
  return new Date(s).toLocaleDateString()
}

function statusVariant(s: string) {
  if (s === 'completed') return 'success'
  if (s === 'pending' || s === 'approved') return 'warning'
  return 'gray'
}

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/orders?page_size=50')
    orders.value = data || []
  } finally {
    loading.value = false
  }
})
</script>

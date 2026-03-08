<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Manager Dashboard</h1>
    <div class="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
      <StatCard title="Students" :value="stats.students" :icon="UsersIcon" />
      <StatCard title="Groups" :value="stats.groups" :icon="UsersIcon" />
      <StatCard title="Open Orders" :value="stats.orders" :icon="ShoppingCartIcon" variant="accent" />
      <StatCard title="Products" :value="stats.products" :icon="ShoppingBagIcon" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import StatCard from '@/components/ui/StatCard.vue'
import { UsersIcon, ShoppingCartIcon, ShoppingBagIcon } from '@heroicons/vue/24/outline'

const stats = ref({
  students: 0,
  groups: 0,
  orders: 0,
  products: 0,
})

onMounted(async () => {
  try {
    const [u, g, o, p] = await Promise.all([
      api.get('/api/v1/users?page_size=1').then((r) => r.data.total ?? 0),
      api.get('/api/v1/groups?page_size=1').then((r) => r.data.total ?? 0),
      api.get('/api/v1/orders/all?status=pending&page_size=1').then((r) => (r.data || []).length),
      api.get('/api/v1/products?page_size=1').then((r) => r.data.total ?? 0),
    ])
    stats.value = { students: u, groups: g, orders: o, products: p }
  } catch {}
})
</script>

<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Shop</h1>
    <div class="mt-6 grid gap-6 sm:grid-cols-2 lg:grid-cols-3">
      <div
        v-for="p in products"
        :key="p.id"
        class="rounded-2xl border bg-white p-6 shadow-soft transition hover:shadow-lg"
      >
        <div class="h-24 rounded-xl bg-primary/10 flex items-center justify-center">
          <ShoppingBagIcon class="h-12 w-12 text-primary" />
        </div>
        <h3 class="mt-4 font-semibold text-text-main">{{ p.name }}</h3>
        <p class="mt-1 text-sm text-text-secondary">{{ p.description || 'No description' }}</p>
        <div class="mt-4 flex items-center justify-between">
          <span class="text-xl font-bold text-accent">{{ p.price }} coins</span>
          <router-link
            :to="`/app/student/shop/${p.id}`"
            class="rounded-xl bg-primary px-4 py-2 text-sm font-medium text-white hover:bg-primary-dark"
          >
            View
          </router-link>
        </div>
      </div>
    </div>
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
    <EmptyState v-else-if="products.length === 0" title="No products" description="Shop is empty" />
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import { ShoppingBagIcon } from '@heroicons/vue/24/outline'
import Loader from '@/components/ui/Loader.vue'
import EmptyState from '@/components/ui/EmptyState.vue'

const products = ref<any[]>([])
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/products?page_size=50')
    products.value = data.items || []
  } finally {
    loading.value = false
  }
})
</script>

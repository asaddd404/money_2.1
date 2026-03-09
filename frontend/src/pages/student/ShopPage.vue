<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6 flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-slate-800">Rewards Shop</h1>
        <p class="text-sm text-slate-500 mt-1">Spend your coins on awesome rewards</p>
      </div>
      <div class="flex items-center gap-2 rounded-2xl bg-green-50 border border-green-100 px-4 py-2">
        <span class="text-lg">🪙</span>
        <span class="font-bold text-green-700">{{ balance }} coins</span>
      </div>
    </div>

    <!-- Search -->
    <div class="mb-6">
      <input v-model="search" placeholder="Search rewards..." class="w-full rounded-xl border border-slate-200 bg-white px-4 py-2.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100" />
    </div>

    <div v-if="loading" class="flex justify-center py-16">
      <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
    </div>

    <div v-else-if="filtered.length === 0" class="py-16 text-center text-slate-400">
      <svg class="mx-auto mb-3 h-14 w-14 text-slate-200" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 10.5V6a3.75 3.75 0 10-7.5 0v4.5m11.356-1.993l1.263 12c.07.665-.45 1.243-1.119 1.243H4.25a1.125 1.125 0 01-1.12-1.243l1.264-12A1.125 1.125 0 015.513 7.5h12.974c.576 0 1.059.435 1.119 1.007z"/></svg>
      No products available
    </div>

    <div v-else class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4">
      <div v-for="p in filtered" :key="p.id" class="rounded-2xl bg-white border border-slate-100 shadow-sm overflow-hidden hover:shadow-md transition flex flex-col">
        <div class="flex h-32 items-center justify-center bg-gradient-to-br from-violet-50 to-violet-100 text-5xl">
          🎁
        </div>
        <div class="p-4 flex flex-col flex-1">
          <h3 class="font-semibold text-slate-800">{{ p.name }}</h3>
          <p class="text-sm text-slate-400 mt-1 flex-1 line-clamp-2">{{ p.description || 'A great reward!' }}</p>
          <div class="mt-3 flex items-center justify-between">
            <span class="inline-flex items-center gap-1 rounded-full bg-green-50 px-2.5 py-1 text-sm font-bold text-green-700">🪙 {{ p.price }}</span>
            <span :class="p.stock > 0 ? 'text-slate-400' : 'text-red-400'" class="text-xs">
              {{ p.stock > 0 ? `${p.stock} left` : 'Out of stock' }}
            </span>
          </div>
          <button
            @click="buyProduct(p)"
            :disabled="p.stock === 0 || balance < p.price || buying === p.id"
            class="mt-3 w-full rounded-xl py-2.5 text-sm font-semibold transition disabled:opacity-50 disabled:cursor-not-allowed"
            :class="p.stock > 0 && balance >= p.price ? 'bg-violet-600 text-white hover:bg-violet-700' : 'bg-slate-100 text-slate-400'"
          >
            {{ buying === p.id ? 'Ordering...' : p.stock === 0 ? 'Out of Stock' : balance < p.price ? 'Not enough coins' : 'Buy Now' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Confirm Modal -->
    <div v-if="confirmProduct" class="fixed inset-0 z-50 flex items-center justify-center bg-black/40 backdrop-blur-sm p-4">
      <div class="w-full max-w-sm rounded-2xl bg-white shadow-2xl p-6 text-center">
        <div class="text-5xl mb-4">🛍️</div>
        <h3 class="text-lg font-bold text-slate-800 mb-1">Confirm Purchase</h3>
        <p class="text-slate-500 text-sm mb-2">You're buying <strong>{{ confirmProduct.name }}</strong></p>
        <p class="text-2xl font-bold text-green-600 mb-6">🪙 {{ confirmProduct.price }} coins</p>
        <div class="flex gap-3">
          <button @click="confirmProduct = null" class="flex-1 rounded-xl border border-slate-200 py-2.5 text-sm font-medium text-slate-600 hover:bg-slate-50 transition">Cancel</button>
          <button @click="confirmBuy" :disabled="buying !== null" class="flex-1 rounded-xl bg-violet-600 py-2.5 text-sm font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60">
            {{ buying ? 'Processing...' : 'Confirm' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Toast -->
    <div v-if="toast" class="fixed bottom-6 right-6 z-50 rounded-xl px-4 py-3 text-sm font-medium text-white shadow-lg" :class="toast.type === 'success' ? 'bg-green-500' : 'bg-red-500'">
      {{ toast.message }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { api } from '@/services/api'

interface Product {
  id: number
  name: string
  description?: string
  price: number
  stock: number
}

const products = ref<Product[]>([])
const loading = ref(true)
const search = ref('')
const balance = ref(0)
const buying = ref<number | null>(null)
const confirmProduct = ref<Product | null>(null)
const toast = ref<{ type: string; message: string } | null>(null)

const filtered = computed(() =>
  products.value.filter(p => p.name.toLowerCase().includes(search.value.toLowerCase()))
)

async function load() {
  loading.value = true
  try {
    const [productsRes, walletRes] = await Promise.all([
      api.get('/api/v1/products?page_size=100'),
      api.get('/api/v1/wallet'),
    ])
    products.value = productsRes.data.items || []
    balance.value = walletRes.data.available_balance || 0
  } finally {
    loading.value = false
  }
}

function buyProduct(p: Product) {
  confirmProduct.value = p
}

async function confirmBuy() {
  if (!confirmProduct.value) return
  buying.value = confirmProduct.value.id
  try {
    await api.post('/api/v1/orders', {
      items: [{ product_id: confirmProduct.value.id, quantity: 1 }]
    })
    confirmProduct.value = null
    showToast('success', 'Order placed successfully! 🎉')
    await load()
  } catch (e: any) {
    showToast('error', e?.response?.data?.detail || 'Failed to place order')
    confirmProduct.value = null
  } finally {
    buying.value = null
  }
}

function showToast(type: string, message: string) {
  toast.value = { type, message }
  setTimeout(() => (toast.value = null), 3000)
}

onMounted(load)
</script>

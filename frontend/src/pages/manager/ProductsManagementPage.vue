<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <!-- Header -->
    <div class="mb-6 flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-slate-800">Products Management</h1>
        <p class="text-sm text-slate-500 mt-1">Manage shop items available to students</p>
      </div>
      <button
        @click="openCreate"
        class="flex items-center gap-2 rounded-xl bg-violet-600 px-4 py-2.5 text-sm font-semibold text-white shadow hover:bg-violet-700 transition"
      >
        <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4"/></svg>
        Add Product
      </button>
    </div>

    <!-- Stats -->
    <div class="mb-6 grid grid-cols-2 gap-4 sm:grid-cols-4">
      <div class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">Total Products</p>
        <p class="text-2xl font-bold text-slate-800">{{ products.length }}</p>
      </div>
      <div class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">In Stock</p>
        <p class="text-2xl font-bold text-green-600">{{ products.filter(p => p.stock > 0).length }}</p>
      </div>
      <div class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">Out of Stock</p>
        <p class="text-2xl font-bold text-red-500">{{ products.filter(p => p.stock === 0).length }}</p>
      </div>
      <div class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">Avg Price</p>
        <p class="text-2xl font-bold text-violet-600">{{ avgPrice }} <span class="text-sm font-normal">coins</span></p>
      </div>
    </div>

    <!-- Table -->
    <div class="rounded-2xl bg-white shadow-sm border border-slate-100 overflow-hidden">
      <div class="flex items-center gap-3 px-4 py-3 border-b border-slate-100">
        <input
          v-model="search"
          placeholder="Search products..."
          class="flex-1 rounded-lg border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100"
        />
      </div>

      <div v-if="loading" class="flex justify-center py-16">
        <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
      </div>

      <div v-else-if="filtered.length === 0" class="py-16 text-center text-slate-400">
        <svg class="mx-auto mb-3 h-12 w-12 text-slate-200" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M20.25 7.5l-.625 10.632a2.25 2.25 0 01-2.247 2.118H6.622a2.25 2.25 0 01-2.247-2.118L3.75 7.5M10 11.25h4M3.375 7.5h17.25c.621 0 1.125-.504 1.125-1.125v-1.5c0-.621-.504-1.125-1.125-1.125H3.375c-.621 0-1.125.504-1.125 1.125v1.5c0 .621.504 1.125 1.125 1.125z"/></svg>
        No products found
      </div>

      <table v-else class="w-full text-sm">
        <thead class="bg-slate-50 text-xs uppercase text-slate-500">
          <tr>
            <th class="px-4 py-3 text-left">Product</th>
            <th class="px-4 py-3 text-left">Price</th>
            <th class="px-4 py-3 text-left">Stock</th>
            <th class="px-4 py-3 text-left">Status</th>
            <th class="px-4 py-3 text-right">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-100">
          <tr v-for="p in filtered" :key="p.id" class="hover:bg-slate-50 transition">
            <td class="px-4 py-3">
              <div class="flex items-center gap-3">
                <div class="flex h-9 w-9 items-center justify-center rounded-xl bg-violet-100 text-violet-600 font-bold text-sm shrink-0">
                  {{ p.name[0].toUpperCase() }}
                </div>
                <div>
                  <p class="font-medium text-slate-800">{{ p.name }}</p>
                  <p class="text-xs text-slate-400 truncate max-w-[180px]">{{ p.description || '—' }}</p>
                </div>
              </div>
            </td>
            <td class="px-4 py-3">
              <span class="inline-flex items-center gap-1 rounded-full bg-green-50 px-2.5 py-1 text-xs font-semibold text-green-700">
                🪙 {{ p.price }}
              </span>
            </td>
            <td class="px-4 py-3 font-medium text-slate-700">{{ p.stock }}</td>
            <td class="px-4 py-3">
              <span :class="p.stock > 0 ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-600'" class="rounded-full px-2.5 py-1 text-xs font-semibold">
                {{ p.stock > 0 ? 'In Stock' : 'Out of Stock' }}
              </span>
            </td>
            <td class="px-4 py-3 text-right">
              <div class="flex items-center justify-end gap-2">
                <button @click="openEdit(p)" class="rounded-lg p-1.5 text-slate-400 hover:bg-violet-50 hover:text-violet-600 transition">
                  <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M16.862 4.487l1.687-1.688a1.875 1.875 0 112.652 2.652L10.582 16.07a4.5 4.5 0 01-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 011.13-1.897l8.932-8.931z"/></svg>
                </button>
                <button @click="confirmDelete(p)" class="rounded-lg p-1.5 text-slate-400 hover:bg-red-50 hover:text-red-500 transition">
                  <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M14.74 9l-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 01-2.244 2.077H8.084a2.25 2.25 0 01-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 00-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 013.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 00-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 00-7.5 0"/></svg>
                </button>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/40 backdrop-blur-sm p-4">
      <div class="w-full max-w-md rounded-2xl bg-white shadow-2xl">
        <div class="flex items-center justify-between border-b px-6 py-4">
          <h2 class="text-lg font-bold text-slate-800">{{ editingProduct ? 'Edit Product' : 'New Product' }}</h2>
          <button @click="showModal = false" class="text-slate-400 hover:text-slate-600">
            <svg class="h-5 w-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
          </button>
        </div>
        <form @submit.prevent="saveProduct" class="p-6 space-y-4">
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Name *</label>
            <input v-model="form.name" required class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100" placeholder="Product name" />
          </div>
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Description</label>
            <textarea v-model="form.description" rows="2" class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100" placeholder="Short description"></textarea>
          </div>
          <div class="grid grid-cols-2 gap-3">
            <div>
              <label class="mb-1 block text-sm font-medium text-slate-700">Price (coins) *</label>
              <input v-model.number="form.price" type="number" min="1" required class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100" placeholder="100" />
            </div>
            <div>
              <label class="mb-1 block text-sm font-medium text-slate-700">Stock *</label>
              <input v-model.number="form.stock" type="number" min="0" required class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100" placeholder="10" />
            </div>
          </div>
          <div v-if="formError" class="rounded-xl bg-red-50 px-3 py-2 text-sm text-red-600">{{ formError }}</div>
          <div class="flex gap-3 pt-2">
            <button type="button" @click="showModal = false" class="flex-1 rounded-xl border border-slate-200 py-2.5 text-sm font-medium text-slate-600 hover:bg-slate-50 transition">Cancel</button>
            <button type="submit" :disabled="saving" class="flex-1 rounded-xl bg-violet-600 py-2.5 text-sm font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60">
              {{ saving ? 'Saving...' : editingProduct ? 'Save Changes' : 'Create Product' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <!-- Delete confirm -->
    <div v-if="showDeleteConfirm" class="fixed inset-0 z-50 flex items-center justify-center bg-black/40 backdrop-blur-sm p-4">
      <div class="w-full max-w-sm rounded-2xl bg-white shadow-2xl p-6 text-center">
        <div class="mx-auto mb-4 flex h-14 w-14 items-center justify-center rounded-full bg-red-100">
          <svg class="h-7 w-7 text-red-500" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 9v3.75m-9.303 3.376c-.866 1.5.217 3.374 1.948 3.374h14.71c1.73 0 2.813-1.874 1.948-3.374L13.949 3.378c-.866-1.5-3.032-1.5-3.898 0L2.697 16.126zM12 15.75h.007v.008H12v-.008z"/></svg>
        </div>
        <h3 class="text-lg font-bold text-slate-800 mb-1">Delete Product?</h3>
        <p class="text-sm text-slate-500 mb-6">This will permanently delete <strong>{{ deletingProduct?.name }}</strong>.</p>
        <div class="flex gap-3">
          <button @click="showDeleteConfirm = false" class="flex-1 rounded-xl border border-slate-200 py-2.5 text-sm font-medium text-slate-600 hover:bg-slate-50 transition">Cancel</button>
          <button @click="deleteProduct" :disabled="saving" class="flex-1 rounded-xl bg-red-500 py-2.5 text-sm font-semibold text-white hover:bg-red-600 transition disabled:opacity-60">
            {{ saving ? 'Deleting...' : 'Delete' }}
          </button>
        </div>
      </div>
    </div>

    <!-- Toast -->
    <div v-if="toast" class="fixed bottom-6 right-6 z-50 rounded-xl px-4 py-3 text-sm font-medium text-white shadow-lg transition" :class="toast.type === 'success' ? 'bg-green-500' : 'bg-red-500'">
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
const showModal = ref(false)
const showDeleteConfirm = ref(false)
const editingProduct = ref<Product | null>(null)
const deletingProduct = ref<Product | null>(null)
const saving = ref(false)
const formError = ref('')
const toast = ref<{ type: string; message: string } | null>(null)

const form = ref({ name: '', description: '', price: 0, stock: 0 })

const filtered = computed(() =>
  products.value.filter(p =>
    p.name.toLowerCase().includes(search.value.toLowerCase())
  )
)

const avgPrice = computed(() => {
  if (!products.value.length) return 0
  return Math.round(products.value.reduce((s, p) => s + p.price, 0) / products.value.length)
})

async function load() {
  loading.value = true
  try {
    const { data } = await api.get('/api/v1/products?page_size=100')
    products.value = data.items || []
  } finally {
    loading.value = false
  }
}

function openCreate() {
  editingProduct.value = null
  form.value = { name: '', description: '', price: 100, stock: 10 }
  formError.value = ''
  showModal.value = true
}

function openEdit(p: Product) {
  editingProduct.value = p
  form.value = { name: p.name, description: p.description || '', price: p.price, stock: p.stock }
  formError.value = ''
  showModal.value = true
}

function confirmDelete(p: Product) {
  deletingProduct.value = p
  showDeleteConfirm.value = true
}

async function saveProduct() {
  formError.value = ''
  saving.value = true
  try {
    if (editingProduct.value) {
      await api.patch(`/api/v1/products/${editingProduct.value.id}`, form.value)
      showToast('success', 'Product updated!')
    } else {
      await api.post('/api/v1/products', form.value)
      showToast('success', 'Product created!')
    }
    showModal.value = false
    await load()
  } catch (e: any) {
    formError.value = e?.response?.data?.detail || 'Something went wrong'
  } finally {
    saving.value = false
  }
}

async function deleteProduct() {
  if (!deletingProduct.value) return
  saving.value = true
  try {
    await api.delete(`/api/v1/products/${deletingProduct.value.id}`)
    showDeleteConfirm.value = false
    showToast('success', 'Product deleted!')
    await load()
  } catch {
    showToast('error', 'Failed to delete product')
  } finally {
    saving.value = false
  }
}

function showToast(type: string, message: string) {
  toast.value = { type, message }
  setTimeout(() => (toast.value = null), 3000)
}

onMounted(load)
</script>

<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-slate-800">Orders Management</h1>
      <p class="text-sm text-slate-500 mt-1">Review and process student orders</p>
    </div>

    <!-- Stats -->
    <div class="mb-6 grid grid-cols-2 gap-4 sm:grid-cols-4">
      <div v-for="s in stats" :key="s.label" class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">{{ s.label }}</p>
        <p class="text-2xl font-bold" :class="s.color">{{ s.value }}</p>
      </div>
    </div>

    <!-- Filters -->
    <div class="mb-4 flex flex-wrap gap-2">
      <button
        v-for="f in statusFilters"
        :key="f.value"
        @click="statusFilter = f.value"
        :class="statusFilter === f.value ? 'bg-violet-600 text-white' : 'bg-white text-slate-600 border border-slate-200 hover:bg-slate-50'"
        class="rounded-xl px-3 py-1.5 text-sm font-medium transition"
      >
        {{ f.label }}
      </button>
    </div>

    <!-- Loading -->
    <div v-if="loading" class="flex justify-center py-16">
      <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
    </div>

    <!-- Empty -->
    <div v-else-if="filtered.length === 0" class="rounded-2xl bg-white border border-slate-100 py-16 text-center text-slate-400">
      <svg class="mx-auto mb-3 h-12 w-12 text-slate-200" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M15.75 10.5V6a3.75 3.75 0 10-7.5 0v4.5m11.356-1.993l1.263 12c.07.665-.45 1.243-1.119 1.243H4.25a1.125 1.125 0 01-1.12-1.243l1.264-12A1.125 1.125 0 015.513 7.5h12.974c.576 0 1.059.435 1.119 1.007z"/></svg>
      No orders found
    </div>

    <!-- Table -->
    <div v-else class="rounded-2xl bg-white shadow-sm border border-slate-100 overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-slate-50 text-xs uppercase text-slate-500">
          <tr>
            <th class="px-4 py-3 text-left">Order #</th>
            <th class="px-4 py-3 text-left">Student</th>
            <th class="px-4 py-3 text-left">Total</th>
            <th class="px-4 py-3 text-left">Status</th>
            <th class="px-4 py-3 text-left">Date</th>
            <th class="px-4 py-3 text-right">Actions</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-100">
          <tr v-for="o in filtered" :key="o.id" class="hover:bg-slate-50 transition">
            <td class="px-4 py-3 font-mono text-slate-700">#{{ o.id }}</td>
            <td class="px-4 py-3 text-slate-700">User #{{ o.user_id }}</td>
            <td class="px-4 py-3">
              <span class="inline-flex items-center gap-1 rounded-full bg-green-50 px-2.5 py-1 text-xs font-semibold text-green-700">🪙 {{ o.total_amount }}</span>
            </td>
            <td class="px-4 py-3">
              <span :class="statusClass(o.status)" class="rounded-full px-2.5 py-1 text-xs font-semibold">{{ o.status }}</span>
            </td>
            <td class="px-4 py-3 text-slate-500 text-xs">{{ formatDate(o.created_at) }}</td>
            <td class="px-4 py-3 text-right">
              <div class="flex items-center justify-end gap-1">
                <template v-if="o.status === 'pending'">
                  <button @click="updateStatus(o, 'approved')" class="rounded-lg px-2.5 py-1 text-xs font-semibold bg-green-50 text-green-700 hover:bg-green-100 transition">Approve</button>
                  <button @click="updateStatus(o, 'rejected')" class="rounded-lg px-2.5 py-1 text-xs font-semibold bg-red-50 text-red-600 hover:bg-red-100 transition">Reject</button>
                </template>
                <template v-else-if="o.status === 'approved'">
                  <button @click="updateStatus(o, 'completed')" class="rounded-lg px-2.5 py-1 text-xs font-semibold bg-violet-50 text-violet-700 hover:bg-violet-100 transition">Complete</button>
                </template>
                <span v-else class="text-xs text-slate-400">—</span>
              </div>
            </td>
          </tr>
        </tbody>
      </table>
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

interface Order {
  id: number
  user_id: number
  total_amount: number
  status: string
  created_at: string
}

const orders = ref<Order[]>([])
const loading = ref(true)
const statusFilter = ref('all')
const toast = ref<{ type: string; message: string } | null>(null)

const statusFilters = [
  { label: 'All', value: 'all' },
  { label: 'Pending', value: 'pending' },
  { label: 'Approved', value: 'approved' },
  { label: 'Completed', value: 'completed' },
  { label: 'Rejected', value: 'rejected' },
  { label: 'Cancelled', value: 'cancelled' },
]

const filtered = computed(() =>
  statusFilter.value === 'all' ? orders.value : orders.value.filter(o => o.status === statusFilter.value)
)

const stats = computed(() => [
  { label: 'Total Orders', value: orders.value.length, color: 'text-slate-800' },
  { label: 'Pending', value: orders.value.filter(o => o.status === 'pending').length, color: 'text-yellow-600' },
  { label: 'Completed', value: orders.value.filter(o => o.status === 'completed').length, color: 'text-green-600' },
  { label: 'Rejected', value: orders.value.filter(o => o.status === 'rejected').length, color: 'text-red-500' },
])

function statusClass(s: string) {
  const map: Record<string, string> = {
    pending: 'bg-yellow-100 text-yellow-700',
    approved: 'bg-blue-100 text-blue-700',
    completed: 'bg-green-100 text-green-700',
    rejected: 'bg-red-100 text-red-600',
    cancelled: 'bg-slate-100 text-slate-500',
  }
  return map[s] || 'bg-slate-100 text-slate-500'
}

function formatDate(d: string) {
  return new Date(d).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' })
}

async function load() {
  loading.value = true
  try {
    const { data } = await api.get('/api/v1/orders/all?page_size=100')
    orders.value = data || []
  } finally {
    loading.value = false
  }
}

async function updateStatus(o: Order, action: string) {
  try {
    await api.post(`/api/v1/orders/${o.id}/${action}`)
    showToast('success', `Order #${o.id} ${action}!`)
    await load()
  } catch (e: any) {
    showToast('error', e?.response?.data?.detail || 'Action failed')
  }
}

function showToast(type: string, message: string) {
  toast.value = { type, message }
  setTimeout(() => (toast.value = null), 3000)
}

onMounted(load)
</script>

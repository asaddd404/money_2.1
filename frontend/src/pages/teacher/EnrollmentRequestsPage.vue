<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-slate-800">Enrollment Requests</h1>
      <p class="text-sm text-slate-500 mt-1">Review and manage student enrollment requests</p>
    </div>

    <!-- Tabs -->
    <div class="mb-4 flex gap-2 flex-wrap">
      <button v-for="t in tabs" :key="t.value" @click="activeTab = t.value"
        :class="activeTab === t.value ? 'bg-violet-600 text-white' : 'bg-white text-slate-600 border border-slate-200 hover:bg-slate-50'"
        class="rounded-xl px-4 py-2 text-sm font-medium transition">
        {{ t.label }}
        <span v-if="t.value === 'pending' && pendingCount > 0"
          class="ml-1.5 rounded-full bg-red-500 text-white text-xs px-1.5 py-0.5">
          {{ pendingCount }}
        </span>
      </button>
    </div>

    <div v-if="loading" class="flex justify-center py-16">
      <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24">
        <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/>
        <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/>
      </svg>
    </div>

    <div v-else-if="filtered.length === 0" class="rounded-2xl bg-white border border-slate-100 py-16 text-center text-slate-400">
      <svg class="mx-auto mb-3 h-12 w-12 text-slate-200" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" d="M9 12h3.75M9 15h3.75M9 18h3.75m3 .75H18a2.25 2.25 0 002.25-2.25V6.108c0-1.135-.845-2.098-1.976-2.192a48.424 48.424 0 00-1.123-.08m-5.801 0c-.065.21-.1.433-.1.664 0 .414.336.75.75.75h4.5a.75.75 0 00.75-.75 2.25 2.25 0 00-.1-.664m-5.8 0A2.251 2.251 0 0113.5 2.25H15c1.012 0 1.867.668 2.15 1.586m-5.8 0c-.376.023-.75.05-1.124.08C9.095 4.01 8.25 4.973 8.25 6.108V8.25m0 0H4.875c-.621 0-1.125.504-1.125 1.125v11.25c0 .621.504 1.125 1.125 1.125h9.75c.621 0 1.125-.504 1.125-1.125V9.375c0-.621-.504-1.125-1.125-1.125H8.25z"/>
      </svg>
      No {{ activeTab === 'all' ? '' : activeTab }} enrollments
    </div>

    <div v-else class="space-y-3">
      <div v-for="e in filtered" :key="e.id"
        class="rounded-2xl bg-white border border-slate-100 shadow-sm p-5 flex items-center justify-between gap-4">
        <div class="flex items-center gap-4 min-w-0">
          <div class="flex h-10 w-10 items-center justify-center rounded-xl bg-violet-100 text-violet-600 font-bold text-sm shrink-0">
            {{ (e.student_name || 'S')[0].toUpperCase() }}
          </div>
          <div class="min-w-0">
            <p class="font-semibold text-slate-800 truncate">{{ e.student_name || `Student #${e.student_id}` }}</p>
            <p class="text-sm text-slate-500">Group: <span class="font-medium">{{ e.group_name || `#${e.group_id}` }}</span></p>
            <p class="text-xs text-slate-400 mt-0.5">{{ formatDate(e.created_at) }}</p>
          </div>
        </div>
        <div class="flex items-center gap-2 shrink-0">
          <span :class="statusClass(e.status)" class="rounded-full px-2.5 py-1 text-xs font-semibold">
            {{ e.status }}
          </span>
          <template v-if="e.status === 'pending'">
            <button @click="action(e, 'approve')" :disabled="acting === e.id"
              class="rounded-lg px-3 py-1.5 text-xs font-semibold bg-green-50 text-green-700 hover:bg-green-100 transition disabled:opacity-50">
              Approve
            </button>
            <button @click="action(e, 'reject')" :disabled="acting === e.id"
              class="rounded-lg px-3 py-1.5 text-xs font-semibold bg-red-50 text-red-600 hover:bg-red-100 transition disabled:opacity-50">
              Reject
            </button>
          </template>
        </div>
      </div>
    </div>

    <!-- Toast -->
    <div v-if="toast" class="fixed bottom-6 right-6 z-50 rounded-xl px-4 py-3 text-sm font-medium text-white shadow-lg"
      :class="toast.type === 'success' ? 'bg-green-500' : 'bg-red-500'">
      {{ toast.message }}
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { api } from '@/services/api'

interface Enrollment {
  id: number
  student_id: number
  group_id: number
  status: string
  student_name?: string
  group_name?: string
  created_at: string
}

const enrollments = ref<Enrollment[]>([])
const loading = ref(true)
const activeTab = ref('pending')
const acting = ref<number | null>(null)
const toast = ref<{ type: string; message: string } | null>(null)

const tabs = [
  { label: 'Pending', value: 'pending' },
  { label: 'Approved', value: 'approved' },
  { label: 'Rejected', value: 'rejected' },
  { label: 'All', value: 'all' },
]

const filtered = computed(() =>
  activeTab.value === 'all'
    ? enrollments.value
    : enrollments.value.filter(e => e.status === activeTab.value)
)

const pendingCount = computed(() =>
  enrollments.value.filter(e => e.status === 'pending').length
)

function statusClass(s: string) {
  const map: Record<string, string> = {
    pending: 'bg-yellow-100 text-yellow-700',
    approved: 'bg-green-100 text-green-700',
    rejected: 'bg-red-100 text-red-600',
  }
  return map[s] || 'bg-slate-100 text-slate-500'
}

function formatDate(d: string) {
  return new Date(d).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric', hour: '2-digit', minute: '2-digit' })
}

async function load() {
  loading.value = true
  try {
    // No mine_only param — backend decides based on role
    const { data } = await api.get('/api/v1/enrollments')
    enrollments.value = data || []
  } finally {
    loading.value = false
  }
}

async function action(e: Enrollment, act: 'approve' | 'reject') {
  acting.value = e.id
  try {
    await api.post(`/api/v1/enrollments/${act}/${e.id}`)
    showToast('success', `Enrollment ${act}d successfully!`)
    await load()
  } catch (err: any) {
    showToast('error', err?.response?.data?.detail || 'Action failed')
  } finally {
    acting.value = null
  }
}

function showToast(type: string, message: string) {
  toast.value = { type, message }
  setTimeout(() => (toast.value = null), 3000)
}

onMounted(load)
</script>

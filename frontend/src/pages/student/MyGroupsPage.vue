<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6 flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-slate-800">My Groups</h1>
        <p class="text-sm text-slate-500 mt-1">Your enrolled groups and pending requests</p>
      </div>
      <button @click="showJoinModal = true" class="flex items-center gap-2 rounded-xl bg-violet-600 px-4 py-2.5 text-sm font-semibold text-white shadow hover:bg-violet-700 transition">
        <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4"/></svg>
        Join Group
      </button>
    </div>

    <div v-if="loading" class="flex justify-center py-16">
      <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
    </div>

    <div v-else-if="enrollments.length === 0" class="rounded-2xl bg-white border border-slate-100 py-16 text-center">
      <svg class="mx-auto mb-3 h-14 w-14 text-slate-200" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M18 18.72a9.094 9.094 0 003.741-.479 3 3 0 00-4.682-2.72m.94 3.198l.001.031c0 .225-.012.447-.037.666A11.944 11.944 0 0112 21c-2.17 0-4.207-.576-5.963-1.584A6.062 6.062 0 016 18.719m12 0a5.971 5.971 0 00-.941-3.197m0 0A5.995 5.995 0 0012 12.75a5.995 5.995 0 00-5.058 2.772m0 0a3 3 0 00-4.681 2.72 8.986 8.986 0 003.74.477m.94-3.197a5.971 5.971 0 00-.94 3.197M15 6.75a3 3 0 11-6 0 3 3 0 016 0zm6 3a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0zm-13.5 0a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0z"/></svg>
      <p class="text-slate-500 font-medium">You haven't joined any groups yet</p>
      <p class="text-slate-400 text-sm mt-1">Click "Join Group" to send a request</p>
    </div>

    <div v-else class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      <div v-for="e in enrollments" :key="e.id" class="rounded-2xl bg-white border border-slate-100 shadow-sm p-5">
        <div class="flex items-start justify-between mb-3">
          <div class="flex items-center gap-3">
            <div class="flex h-10 w-10 items-center justify-center rounded-xl bg-violet-100 text-violet-600 font-bold text-sm shrink-0">
              {{ (e.group_name || 'G')[0].toUpperCase() }}
            </div>
            <div>
              <p class="font-semibold text-slate-800">{{ e.group_name || `Group #${e.group_id}` }}</p>
              <p class="text-xs text-slate-400">Joined {{ formatDate(e.created_at) }}</p>
            </div>
          </div>
          <span :class="statusClass(e.status)" class="rounded-full px-2.5 py-1 text-xs font-semibold shrink-0">{{ e.status }}</span>
        </div>
        <div v-if="e.status === 'approved'" class="flex items-center gap-1 text-xs text-green-600 font-medium">
          <svg class="h-3.5 w-3.5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4.5 12.75l6 6 9-13.5"/></svg>
          Active member
        </div>
        <div v-else-if="e.status === 'pending'" class="text-xs text-yellow-600 font-medium">⏳ Awaiting approval</div>
        <div v-else-if="e.status === 'rejected'" class="text-xs text-red-500 font-medium">❌ Request rejected</div>
      </div>
    </div>

    <!-- Join Group Modal -->
    <div v-if="showJoinModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/40 backdrop-blur-sm p-4">
      <div class="w-full max-w-md rounded-2xl bg-white shadow-2xl">
        <div class="flex items-center justify-between border-b px-6 py-4">
          <h2 class="text-lg font-bold text-slate-800">Join a Group</h2>
          <button @click="showJoinModal = false" class="text-slate-400 hover:text-slate-600">
            <svg class="h-5 w-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
          </button>
        </div>

        <!-- Available Groups -->
        <div class="p-6">
          <div v-if="groupsLoading" class="flex justify-center py-8">
            <svg class="h-6 w-6 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
          </div>
          <div v-else class="space-y-2 max-h-64 overflow-y-auto mb-4">
            <div v-for="g in availableGroups" :key="g.id"
              @click="selectedGroupId = g.id"
              :class="selectedGroupId === g.id ? 'border-violet-500 bg-violet-50' : 'border-slate-200 hover:border-violet-300'"
              class="flex items-center justify-between rounded-xl border p-3 cursor-pointer transition">
              <div>
                <p class="font-medium text-slate-800 text-sm">{{ g.name }}</p>
                <p class="text-xs text-slate-400">{{ g.teacher_name || 'No teacher' }} · {{ g.student_count ?? 0 }} students</p>
              </div>
              <div v-if="selectedGroupId === g.id" class="h-5 w-5 rounded-full bg-violet-600 flex items-center justify-center">
                <svg class="h-3 w-3 text-white" fill="none" stroke="currentColor" stroke-width="3" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M4.5 12.75l6 6 9-13.5"/></svg>
              </div>
            </div>
          </div>
          <div v-if="joinError" class="mb-3 rounded-xl bg-red-50 px-3 py-2 text-sm text-red-600">{{ joinError }}</div>
          <div class="flex gap-3">
            <button @click="showJoinModal = false" class="flex-1 rounded-xl border border-slate-200 py-2.5 text-sm font-medium text-slate-600 hover:bg-slate-50 transition">Cancel</button>
            <button @click="joinGroup" :disabled="!selectedGroupId || joining" class="flex-1 rounded-xl bg-violet-600 py-2.5 text-sm font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60">
              {{ joining ? 'Sending...' : 'Send Request' }}
            </button>
          </div>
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
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'

const enrollments = ref<any[]>([])
const loading = ref(true)
const showJoinModal = ref(false)
const availableGroups = ref<any[]>([])
const groupsLoading = ref(false)
const selectedGroupId = ref<number | null>(null)
const joining = ref(false)
const joinError = ref('')
const toast = ref<{ type: string; message: string } | null>(null)

function statusClass(s: string) {
  const map: Record<string, string> = {
    pending: 'bg-yellow-100 text-yellow-700',
    approved: 'bg-green-100 text-green-700',
    rejected: 'bg-red-100 text-red-600',
  }
  return map[s] || 'bg-slate-100 text-slate-500'
}

function formatDate(d: string) {
  return new Date(d).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' })
}

async function load() {
  loading.value = true
  try {
    const { data } = await api.get('/api/v1/enrollments?mine_only=true')
    enrollments.value = data || []
  } finally {
    loading.value = false
  }
}

async function loadGroups() {
  groupsLoading.value = true
  try {
    const { data } = await api.get('/api/v1/groups?page_size=100')
    availableGroups.value = (data.items || []).filter((g: any) => g.is_active)
  } finally {
    groupsLoading.value = false
  }
}

async function joinGroup() {
  if (!selectedGroupId.value) return
  joinError.value = ''
  joining.value = true
  try {
    await api.post('/api/v1/enrollments', { group_id: selectedGroupId.value })
    showJoinModal.value = false
    selectedGroupId.value = null
    showToast('success', 'Enrollment request sent!')
    await load()
  } catch (e: any) {
    joinError.value = e?.response?.data?.detail || 'Failed to send request'
  } finally {
    joining.value = false
  }
}

function showToast(type: string, message: string) {
  toast.value = { type, message }
  setTimeout(() => (toast.value = null), 3000)
}

onMounted(async () => {
  await load()
  await loadGroups()
})
</script>

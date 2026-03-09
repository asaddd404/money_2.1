<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-slate-800">Users Management</h1>
      <p class="text-sm text-slate-500 mt-1">View and manage all platform users</p>
    </div>

    <!-- Filters -->
    <div class="mb-4 flex flex-wrap gap-2">
      <button v-for="r in roleFilters" :key="r.value" @click="roleFilter = r.value"
        :class="roleFilter === r.value ? 'bg-violet-600 text-white' : 'bg-white text-slate-600 border border-slate-200 hover:bg-slate-50'"
        class="rounded-xl px-3 py-1.5 text-sm font-medium transition">
        {{ r.label }}
      </button>
      <input v-model="search" placeholder="Search by name or email..." class="ml-auto rounded-xl border border-slate-200 bg-white px-3 py-1.5 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 w-64" />
    </div>

    <div v-if="loading" class="flex justify-center py-16">
      <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
    </div>

    <div v-else-if="filtered.length === 0" class="rounded-2xl bg-white border border-slate-100 py-16 text-center text-slate-400">
      No users found
    </div>

    <div v-else class="rounded-2xl bg-white shadow-sm border border-slate-100 overflow-hidden">
      <table class="w-full text-sm">
        <thead class="bg-slate-50 text-xs uppercase text-slate-500">
          <tr>
            <th class="px-4 py-3 text-left">User</th>
            <th class="px-4 py-3 text-left">Role</th>
            <th class="px-4 py-3 text-left">Status</th>
            <th class="px-4 py-3 text-left">Joined</th>
          </tr>
        </thead>
        <tbody class="divide-y divide-slate-100">
          <tr v-for="u in filtered" :key="u.id" class="hover:bg-slate-50 transition">
            <td class="px-4 py-3">
              <div class="flex items-center gap-3">
                <div class="flex h-8 w-8 items-center justify-center rounded-full bg-violet-100 text-violet-600 font-bold text-xs shrink-0">
                  {{ u.full_name[0].toUpperCase() }}
                </div>
                <div>
                  <p class="font-medium text-slate-800">{{ u.full_name }}</p>
                  <p class="text-xs text-slate-400">{{ u.email }}</p>
                </div>
              </div>
            </td>
            <td class="px-4 py-3">
              <span :class="roleClass(u.role)" class="rounded-full px-2.5 py-1 text-xs font-semibold">{{ u.role }}</span>
            </td>
            <td class="px-4 py-3">
              <span :class="u.is_active ? 'bg-green-100 text-green-700' : 'bg-red-100 text-red-600'" class="rounded-full px-2.5 py-1 text-xs font-semibold">
                {{ u.is_active ? 'Active' : 'Inactive' }}
              </span>
            </td>
            <td class="px-4 py-3 text-xs text-slate-400">{{ formatDate(u.created_at) }}</td>
          </tr>
        </tbody>
      </table>

      <!-- Pagination -->
      <div class="flex items-center justify-between border-t border-slate-100 px-4 py-3">
        <p class="text-xs text-slate-400">Showing {{ filtered.length }} of {{ users.length }} users</p>
        <div class="flex gap-2">
          <button @click="page--" :disabled="page === 1" class="rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-600 hover:bg-slate-50 disabled:opacity-40 transition">Prev</button>
          <button @click="page++" :disabled="!hasMore" class="rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-600 hover:bg-slate-50 disabled:opacity-40 transition">Next</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted, watch } from 'vue'
import { api } from '@/services/api'

interface User {
  id: number
  full_name: string
  email: string
  role: string
  is_active: boolean
  created_at: string
}

const users = ref<User[]>([])
const loading = ref(true)
const search = ref('')
const roleFilter = ref('all')
const page = ref(1)
const hasMore = ref(false)
const PAGE_SIZE = 50

const roleFilters = [
  { label: 'All', value: 'all' },
  { label: 'Students', value: 'student' },
  { label: 'Teachers', value: 'teacher' },
  { label: 'Managers', value: 'manager' },
  { label: 'Admins', value: 'admin' },
]

const filtered = computed(() => {
  let list = users.value
  if (search.value) {
    const q = search.value.toLowerCase()
    list = list.filter(u => u.full_name.toLowerCase().includes(q) || u.email.toLowerCase().includes(q))
  }
  return list
})

function roleClass(r: string) {
  const map: Record<string, string> = {
    admin: 'bg-red-100 text-red-700',
    manager: 'bg-violet-100 text-violet-700',
    teacher: 'bg-blue-100 text-blue-700',
    student: 'bg-green-100 text-green-700',
  }
  return map[r] || 'bg-slate-100 text-slate-500'
}

function formatDate(d: string) {
  return new Date(d).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', year: 'numeric' })
}

async function load() {
  loading.value = true
  try {
    const roleParam = roleFilter.value !== 'all' ? `&role=${roleFilter.value}` : ''
    const { data } = await api.get(`/api/v1/users?page=${page.value}&page_size=${PAGE_SIZE}${roleParam}`)
    users.value = data.items || []
    hasMore.value = data.total > page.value * PAGE_SIZE
  } finally {
    loading.value = false
  }
}

watch([roleFilter, page], load)
onMounted(load)
</script>

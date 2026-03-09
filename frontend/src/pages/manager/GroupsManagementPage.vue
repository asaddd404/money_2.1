<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6 flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-slate-800">Groups Management</h1>
        <p class="text-sm text-slate-500 mt-1">Create and manage student groups</p>
      </div>
      <button @click="openCreate" class="flex items-center gap-2 rounded-xl bg-violet-600 px-4 py-2.5 text-sm font-semibold text-white shadow hover:bg-violet-700 transition">
        <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M12 4v16m8-8H4"/></svg>
        Create Group
      </button>
    </div>

    <!-- Stats -->
    <div class="mb-6 grid grid-cols-2 gap-4 sm:grid-cols-3">
      <div class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">Total Groups</p>
        <p class="text-2xl font-bold text-slate-800">{{ groups.length }}</p>
      </div>
      <div class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">Active</p>
        <p class="text-2xl font-bold text-green-600">{{ groups.filter(g => g.is_active).length }}</p>
      </div>
      <div class="rounded-2xl bg-white p-4 shadow-sm border border-slate-100">
        <p class="text-xs text-slate-500">Inactive</p>
        <p class="text-2xl font-bold text-slate-400">{{ groups.filter(g => !g.is_active).length }}</p>
      </div>
    </div>

    <!-- Search -->
    <div class="mb-4">
      <input v-model="search" placeholder="Search groups..." class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 bg-white" />
    </div>

    <!-- Loading -->
    <div v-if="loading" class="flex justify-center py-16">
      <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
    </div>

    <!-- Empty -->
    <div v-else-if="filtered.length === 0" class="rounded-2xl bg-white border border-slate-100 py-16 text-center text-slate-400">
      <svg class="mx-auto mb-3 h-12 w-12 text-slate-200" fill="none" stroke="currentColor" stroke-width="1.5" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M18 18.72a9.094 9.094 0 003.741-.479 3 3 0 00-4.682-2.72m.94 3.198l.001.031c0 .225-.012.447-.037.666A11.944 11.944 0 0112 21c-2.17 0-4.207-.576-5.963-1.584A6.062 6.062 0 016 18.719m12 0a5.971 5.971 0 00-.941-3.197m0 0A5.995 5.995 0 0012 12.75a5.995 5.995 0 00-5.058 2.772m0 0a3 3 0 00-4.681 2.72 8.986 8.986 0 003.74.477m.94-3.197a5.971 5.971 0 00-.94 3.197M15 6.75a3 3 0 11-6 0 3 3 0 016 0zm6 3a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0zm-13.5 0a2.25 2.25 0 11-4.5 0 2.25 2.25 0 014.5 0z"/></svg>
      No groups found
    </div>

    <!-- Grid -->
    <div v-else class="grid gap-4 sm:grid-cols-2 lg:grid-cols-3">
      <div v-for="g in filtered" :key="g.id" class="rounded-2xl bg-white border border-slate-100 shadow-sm p-5 flex flex-col gap-3 hover:shadow-md transition">
        <div class="flex items-start justify-between">
          <div class="flex items-center gap-3">
            <div class="flex h-10 w-10 items-center justify-center rounded-xl bg-violet-100 text-violet-600 font-bold text-sm shrink-0">
              {{ g.name[0].toUpperCase() }}
            </div>
            <div>
              <p class="font-semibold text-slate-800">{{ g.name }}</p>
              <p class="text-xs text-slate-400">{{ g.teacher_name || 'No teacher' }}</p>
            </div>
          </div>
          <span :class="g.is_active ? 'bg-green-100 text-green-700' : 'bg-slate-100 text-slate-500'" class="rounded-full px-2 py-0.5 text-xs font-semibold">
            {{ g.is_active ? 'Active' : 'Inactive' }}
          </span>
        </div>
        <p class="text-sm text-slate-500 line-clamp-2">{{ g.description || 'No description' }}</p>
        <div class="flex items-center justify-between pt-1 border-t border-slate-100">
          <span class="text-xs text-slate-400">👥 {{ g.student_count ?? 0 }} students</span>
          <div class="flex gap-2">
            <button @click="openEdit(g)" class="rounded-lg p-1.5 text-slate-400 hover:bg-violet-50 hover:text-violet-600 transition">
              <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M16.862 4.487l1.687-1.688a1.875 1.875 0 112.652 2.652L10.582 16.07a4.5 4.5 0 01-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 011.13-1.897l8.932-8.931z"/></svg>
            </button>
            <button @click="confirmDelete(g)" class="rounded-lg p-1.5 text-slate-400 hover:bg-red-50 hover:text-red-500 transition">
              <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M14.74 9l-.346 9m-4.788 0L9.26 9m9.968-3.21c.342.052.682.107 1.022.166m-1.022-.165L18.16 19.673a2.25 2.25 0 01-2.244 2.077H8.084a2.25 2.25 0 01-2.244-2.077L4.772 5.79m14.456 0a48.108 48.108 0 00-3.478-.397m-12 .562c.34-.059.68-.114 1.022-.165m0 0a48.11 48.11 0 013.478-.397m7.5 0v-.916c0-1.18-.91-2.164-2.09-2.201a51.964 51.964 0 00-3.32 0c-1.18.037-2.09 1.022-2.09 2.201v.916m7.5 0a48.667 48.667 0 00-7.5 0"/></svg>
            </button>
          </div>
        </div>
      </div>
    </div>

    <!-- Modal Create/Edit -->
    <div v-if="showModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/40 backdrop-blur-sm p-4">
      <div class="w-full max-w-md rounded-2xl bg-white shadow-2xl">
        <div class="flex items-center justify-between border-b px-6 py-4">
          <h2 class="text-lg font-bold text-slate-800">{{ editingGroup ? 'Edit Group' : 'New Group' }}</h2>
          <button @click="showModal = false" class="text-slate-400 hover:text-slate-600">
            <svg class="h-5 w-5" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M6 18L18 6M6 6l12 12"/></svg>
          </button>
        </div>
        <form @submit.prevent="saveGroup" class="p-6 space-y-4">
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Group Name *</label>
            <input v-model="form.name" required class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100" placeholder="e.g. Math A1" />
          </div>
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Description</label>
            <textarea v-model="form.description" rows="2" class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100" placeholder="Optional description"></textarea>
          </div>

          <!-- Teacher dropdown -->
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Teacher *</label>
            <div v-if="teachersLoading" class="flex items-center gap-2 rounded-xl border border-slate-200 px-3 py-2 text-sm text-slate-400">
              <svg class="h-4 w-4 animate-spin" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
              Loading teachers...
            </div>
            <select
              v-else
              v-model="form.teacher_id"
              required
              class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 bg-white"
            >
              <option :value="0" disabled>— Select a teacher —</option>
              <option v-for="t in teachers" :key="t.id" :value="t.id">
                {{ t.full_name }} ({{ t.email }})
              </option>
            </select>
            <p v-if="teachers.length === 0 && !teachersLoading" class="text-xs text-red-500 mt-1">
              No teachers found. Create a teacher account first via "Create User".
            </p>
          </div>

          <div class="flex items-center gap-2">
            <input v-model="form.is_active" type="checkbox" id="is_active" class="h-4 w-4 rounded accent-violet-600" />
            <label for="is_active" class="text-sm font-medium text-slate-700">Active</label>
          </div>

          <div v-if="formError" class="rounded-xl bg-red-50 px-3 py-2 text-sm text-red-600">{{ formError }}</div>
          <div class="flex gap-3 pt-2">
            <button type="button" @click="showModal = false" class="flex-1 rounded-xl border border-slate-200 py-2.5 text-sm font-medium text-slate-600 hover:bg-slate-50 transition">Cancel</button>
            <button type="submit" :disabled="saving || form.teacher_id === 0" class="flex-1 rounded-xl bg-violet-600 py-2.5 text-sm font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60">
              {{ saving ? 'Saving...' : editingGroup ? 'Save Changes' : 'Create Group' }}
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
        <h3 class="text-lg font-bold text-slate-800 mb-1">Delete Group?</h3>
        <p class="text-sm text-slate-500 mb-6">This will permanently delete <strong>{{ deletingGroup?.name }}</strong>.</p>
        <div class="flex gap-3">
          <button @click="showDeleteConfirm = false" class="flex-1 rounded-xl border border-slate-200 py-2.5 text-sm font-medium text-slate-600 hover:bg-slate-50 transition">Cancel</button>
          <button @click="deleteGroup" :disabled="saving" class="flex-1 rounded-xl bg-red-500 py-2.5 text-sm font-semibold text-white hover:bg-red-600 transition disabled:opacity-60">
            {{ saving ? 'Deleting...' : 'Delete' }}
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

interface Group {
  id: number
  name: string
  description?: string
  is_active: boolean
  teacher_id: number
  teacher_name?: string
  student_count?: number
}

interface Teacher {
  id: number
  full_name: string
  email: string
}

const groups = ref<Group[]>([])
const teachers = ref<Teacher[]>([])
const loading = ref(true)
const teachersLoading = ref(false)
const search = ref('')
const showModal = ref(false)
const showDeleteConfirm = ref(false)
const editingGroup = ref<Group | null>(null)
const deletingGroup = ref<Group | null>(null)
const saving = ref(false)
const formError = ref('')
const toast = ref<{ type: string; message: string } | null>(null)
const form = ref({ name: '', description: '', teacher_id: 0, is_active: true })

const filtered = computed(() =>
  groups.value.filter(g => g.name.toLowerCase().includes(search.value.toLowerCase()))
)

async function load() {
  loading.value = true
  try {
    const { data } = await api.get('/api/v1/groups?page_size=100')
    groups.value = data.items || []
  } finally {
    loading.value = false
  }
}

async function loadTeachers() {
  teachersLoading.value = true
  try {
    const { data } = await api.get('/api/v1/users?page_size=100&role=teacher')
    teachers.value = data.items || []
  } finally {
    teachersLoading.value = false
  }
}

async function openCreate() {
  editingGroup.value = null
  form.value = { name: '', description: '', teacher_id: 0, is_active: true }
  formError.value = ''
  showModal.value = true
  await loadTeachers()
}

async function openEdit(g: Group) {
  editingGroup.value = g
  form.value = { name: g.name, description: g.description || '', teacher_id: g.teacher_id, is_active: g.is_active }
  formError.value = ''
  showModal.value = true
  await loadTeachers()
}

function confirmDelete(g: Group) {
  deletingGroup.value = g
  showDeleteConfirm.value = true
}

async function saveGroup() {
  formError.value = ''
  saving.value = true
  try {
    if (editingGroup.value) {
      await api.patch(`/api/v1/groups/${editingGroup.value.id}`, form.value)
      showToast('success', 'Group updated!')
    } else {
      await api.post('/api/v1/groups', form.value)
      showToast('success', 'Group created!')
    }
    showModal.value = false
    await load()
  } catch (e: any) {
    formError.value = e?.response?.data?.detail || 'Something went wrong'
  } finally {
    saving.value = false
  }
}

async function deleteGroup() {
  if (!deletingGroup.value) return
  saving.value = true
  try {
    await api.delete(`/api/v1/groups/${deletingGroup.value.id}`)
    showDeleteConfirm.value = false
    showToast('success', 'Group deleted!')
    await load()
  } catch {
    showToast('error', 'Failed to delete group')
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
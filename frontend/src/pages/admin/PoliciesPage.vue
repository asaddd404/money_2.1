<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-slate-800">Teacher Policies</h1>
      <p class="text-sm text-slate-500 mt-1">Configure rules and limits for teacher actions</p>
    </div>

    <div v-if="loading" class="flex justify-center py-16">
      <svg class="h-8 w-8 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
    </div>

    <div v-else class="space-y-4 max-w-2xl">
      <div v-for="p in policies" :key="p.id" class="rounded-2xl bg-white border border-slate-100 shadow-sm p-5">
        <div class="flex items-start justify-between gap-4">
          <div class="flex-1">
            <p class="font-semibold text-slate-800">{{ formatKey(p.key) }}</p>
            <p class="text-sm text-slate-400 mt-0.5">{{ p.description || p.key }}</p>
          </div>
          <div class="flex items-center gap-2">
            <template v-if="editingKey === p.key">
              <input v-model="editValue" type="text" class="w-24 rounded-xl border border-violet-300 px-3 py-1.5 text-sm outline-none focus:ring-2 focus:ring-violet-100" />
              <button @click="save(p)" :disabled="saving" class="rounded-lg bg-violet-600 px-3 py-1.5 text-xs font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60">Save</button>
              <button @click="editingKey = null" class="rounded-lg border border-slate-200 px-3 py-1.5 text-xs font-medium text-slate-600 hover:bg-slate-50 transition">Cancel</button>
            </template>
            <template v-else>
              <span class="rounded-xl bg-violet-50 px-3 py-1.5 text-sm font-bold text-violet-700">{{ p.value }}</span>
              <button @click="startEdit(p)" class="rounded-lg p-1.5 text-slate-400 hover:bg-violet-50 hover:text-violet-600 transition">
                <svg class="h-4 w-4" fill="none" stroke="currentColor" stroke-width="2" viewBox="0 0 24 24"><path stroke-linecap="round" stroke-linejoin="round" d="M16.862 4.487l1.687-1.688a1.875 1.875 0 112.652 2.652L10.582 16.07a4.5 4.5 0 01-1.897 1.13L6 18l.8-2.685a4.5 4.5 0 011.13-1.897l8.932-8.931z"/></svg>
              </button>
            </template>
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

interface Policy {
  id: number
  key: string
  value: string
  description?: string
}

const policies = ref<Policy[]>([])
const loading = ref(true)
const editingKey = ref<string | null>(null)
const editValue = ref('')
const saving = ref(false)
const toast = ref<{ type: string; message: string } | null>(null)

function formatKey(k: string) {
  return k.replace(/_/g, ' ').replace(/\b\w/g, c => c.toUpperCase())
}

function startEdit(p: Policy) {
  editingKey.value = p.key
  editValue.value = p.value
}

async function save(p: Policy) {
  saving.value = true
  try {
    await api.patch(`/api/v1/policies/${p.key}`, { value: editValue.value })
    p.value = editValue.value
    editingKey.value = null
    showToast('success', 'Policy updated!')
  } catch (e: any) {
    showToast('error', e?.response?.data?.detail || 'Failed to update')
  } finally {
    saving.value = false
  }
}

function showToast(type: string, message: string) {
  toast.value = { type, message }
  setTimeout(() => (toast.value = null), 3000)
}

async function load() {
  loading.value = true
  try {
    const { data } = await api.get('/api/v1/policies')
    policies.value = data || []
  } finally {
    loading.value = false
  }
}

onMounted(load)
</script>

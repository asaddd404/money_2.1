<template>
  <div class="min-h-screen bg-slate-50 p-6">
    <div class="mb-6">
      <h1 class="text-2xl font-bold text-slate-800">Award Coins</h1>
      <p class="text-sm text-slate-500 mt-1">Reward your students for their achievements</p>
    </div>

    <div class="grid gap-6 lg:grid-cols-2">
      <!-- Award Form -->
      <div class="rounded-2xl bg-white border border-slate-100 shadow-sm p-6">
        <h2 class="text-base font-semibold text-slate-800 mb-4">Give Award</h2>
        <form @submit.prevent="submitAward" class="space-y-4">

          <!-- Student dropdown -->
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Student *</label>
            <div v-if="studentsLoading" class="flex items-center gap-2 rounded-xl border border-slate-200 px-3 py-2 text-sm text-slate-400">
              <svg class="h-4 w-4 animate-spin" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
              Loading students...
            </div>
            <select
              v-else
              v-model="form.student_id"
              required
              class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100 bg-white"
            >
              <option :value="0" disabled>— Select a student —</option>
              <optgroup v-for="group in groupsWithStudents" :key="group.id" :label="group.name">
                <option v-for="s in group.students" :key="s.id" :value="s.id">
                  {{ s.full_name }} ({{ s.email }})
                </option>
              </optgroup>
            </select>
            <p v-if="!studentsLoading && groupsWithStudents.length === 0" class="text-xs text-slate-400 mt-1">
              No students enrolled in your groups yet.
            </p>
          </div>

          <!-- Amount -->
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Amount (coins) *</label>
            <div class="flex gap-2 mb-2">
              <button v-for="preset in [5, 10, 25, 50]" :key="preset" type="button"
                @click="form.amount = preset"
                :class="form.amount === preset ? 'bg-violet-600 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'"
                class="rounded-lg px-3 py-1.5 text-sm font-semibold transition">
                {{ preset }}
              </button>
            </div>
            <input v-model.number="form.amount" type="number" min="1" required
              class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100"
              placeholder="Or enter custom amount" />
          </div>

          <!-- Reason -->
          <div>
            <label class="mb-1 block text-sm font-medium text-slate-700">Reason *</label>
            <div class="flex flex-wrap gap-2 mb-2">
              <button v-for="r in reasons" :key="r" type="button"
                @click="form.reason = r"
                :class="form.reason === r ? 'bg-violet-600 text-white' : 'bg-slate-100 text-slate-600 hover:bg-slate-200'"
                class="rounded-lg px-3 py-1.5 text-xs font-medium transition">
                {{ r }}
              </button>
            </div>
            <input v-model="form.reason" required
              class="w-full rounded-xl border border-slate-200 px-3 py-2 text-sm outline-none focus:border-violet-400 focus:ring-2 focus:ring-violet-100"
              placeholder="Or enter custom reason" />
          </div>

          <div v-if="formError" class="rounded-xl bg-red-50 px-3 py-2 text-sm text-red-600">{{ formError }}</div>
          <div v-if="formSuccess" class="rounded-xl bg-green-50 px-3 py-2 text-sm text-green-700">🎉 {{ formSuccess }}</div>

          <button type="submit" :disabled="saving || form.student_id === 0"
            class="w-full rounded-xl bg-violet-600 py-3 text-sm font-semibold text-white hover:bg-violet-700 transition disabled:opacity-60">
            {{ saving ? 'Awarding...' : '🪙 Award Coins' }}
          </button>
        </form>
      </div>

      <!-- Recent History -->
      <div class="rounded-2xl bg-white border border-slate-100 shadow-sm p-6">
        <h2 class="text-base font-semibold text-slate-800 mb-4">Recent Awards</h2>
        <div v-if="historyLoading" class="flex justify-center py-8">
          <svg class="h-6 w-6 animate-spin text-violet-500" fill="none" viewBox="0 0 24 24"><circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"/><path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8v8z"/></svg>
        </div>
        <div v-else-if="history.length === 0" class="py-8 text-center text-slate-400 text-sm">No awards yet</div>
        <div v-else class="space-y-3 max-h-96 overflow-y-auto">
          <div v-for="h in history" :key="h.id" class="flex items-center justify-between rounded-xl bg-slate-50 px-4 py-3">
            <div>
              <p class="text-sm font-medium text-slate-700">{{ studentName(h.wallet_id) || `Wallet #${h.wallet_id}` }}</p>
              <p class="text-xs text-slate-400">{{ h.description || 'Award' }}</p>
              <p class="text-xs text-slate-400">{{ formatDate(h.created_at) }}</p>
            </div>
            <span class="text-sm font-bold text-green-600">+{{ h.amount }} 🪙</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'

interface Student {
  id: number
  full_name: string
  email: string
}

interface GroupWithStudents {
  id: number
  name: string
  students: Student[]
}

const form = ref({ student_id: 0, amount: 10, reason: '' })
const saving = ref(false)
const formError = ref('')
const formSuccess = ref('')
const history = ref<any[]>([])
const historyLoading = ref(true)
const studentsLoading = ref(true)
const groupsWithStudents = ref<GroupWithStudents[]>([])
const allStudents = ref<Student[]>([])

const reasons = ['Homework', 'Participation', 'Test Score', 'Helping Others', 'Extra Work']

function studentName(walletId: number) {
  // Try to find by wallet — approximate match by position in history
  return null
}

async function loadStudents() {
  studentsLoading.value = true
  try {
    // Load teacher's groups
    const { data: groupsData } = await api.get('/api/v1/groups?page_size=100')
    const groups = groupsData.items || []

    // For each group load enrolled students
    const result: GroupWithStudents[] = []
    for (const group of groups) {
      try {
        const { data: enrollments } = await api.get(`/api/v1/enrollments?mine_only=false&group_id=${group.id}`)
        const approved = (enrollments || []).filter((e: any) => e.status === 'approved')
        // Load user details for each enrolled student
        const students: Student[] = []
        for (const enrollment of approved) {
          try {
            const { data: user } = await api.get(`/api/v1/users/${enrollment.student_id}`)
            students.push({ id: user.id, full_name: user.full_name, email: user.email })
            allStudents.value.push({ id: user.id, full_name: user.full_name, email: user.email })
          } catch { /* skip */ }
        }
        if (students.length > 0) {
          result.push({ id: group.id, name: group.name, students })
        }
      } catch { /* skip */ }
    }
    groupsWithStudents.value = result
  } finally {
    studentsLoading.value = false
  }
}

async function submitAward() {
  formError.value = ''
  formSuccess.value = ''
  saving.value = true
  try {
    const student = allStudents.value.find(s => s.id === form.value.student_id)
    await api.post('/api/v1/awards', {
      student_id: form.value.student_id,
      amount: form.value.amount,
      reason: form.value.reason,
    })
    formSuccess.value = `Awarded ${form.value.amount} coins to ${student?.full_name || 'student'}!`
    form.value = { student_id: 0, amount: 10, reason: '' }
    await loadHistory()
  } catch (e: any) {
    formError.value = e?.response?.data?.detail || 'Failed to award coins'
  } finally {
    saving.value = false
  }
}

async function loadHistory() {
  historyLoading.value = true
  try {
    const { data } = await api.get('/api/v1/awards/history?limit=20')
    history.value = data || []
  } finally {
    historyLoading.value = false
  }
}

function formatDate(d: string) {
  return new Date(d).toLocaleDateString('en-GB', { day: '2-digit', month: 'short', hour: '2-digit', minute: '2-digit' })
}

onMounted(async () => {
  await Promise.all([loadStudents(), loadHistory()])
})
</script>
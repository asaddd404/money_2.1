<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">My Groups</h1>
    <p class="mt-1 text-text-secondary">Your enrollments and available groups to join</p>

    <h2 class="mt-8 font-semibold text-text-main">My Enrollments</h2>
    <div class="mt-4 space-y-4">
      <div
        v-for="e in enrollments"
        :key="e.id"
        class="rounded-2xl border bg-white p-6 shadow-soft"
      >
        <div class="flex items-center justify-between">
          <div>
            <h3 class="font-semibold text-text-main">{{ e.group_name }}</h3>
            <Badge :variant="e.status === 'approved' ? 'success' : e.status === 'pending' ? 'warning' : 'error'">
              {{ e.status }}
            </Badge>
          </div>
        </div>
      </div>
      <EmptyState
        v-if="!loading && enrollments.length === 0"
        title="No groups yet"
        description="Request to join a group below"
      />
    </div>

    <h2 class="mt-8 font-semibold text-text-main">Available Groups to Join</h2>
    <div class="mt-4 space-y-4">
      <div
        v-for="g in availableGroups"
        :key="g.id"
        class="rounded-2xl border bg-white p-6 shadow-soft"
      >
        <div class="flex items-center justify-between">
          <div>
            <h3 class="font-semibold text-text-main">{{ g.name }}</h3>
            <p class="text-sm text-text-secondary">{{ g.description || 'No description' }}</p>
            <p class="text-sm text-text-secondary">Teacher: {{ g.teacher_name }}</p>
          </div>
          <button
            class="rounded-xl bg-primary px-4 py-2 font-medium text-white hover:bg-primary-dark disabled:opacity-50"
            :disabled="joiningId === g.id"
            @click="requestJoin(g.id)"
          >
            {{ joiningId === g.id ? 'Requesting...' : 'Request Join' }}
          </button>
        </div>
      </div>
    </div>

    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { api } from '@/services/api'
import { useToast } from '@/composables/useToast'
import Badge from '@/components/ui/Badge.vue'
import EmptyState from '@/components/ui/EmptyState.vue'
import Loader from '@/components/ui/Loader.vue'

const enrollments = ref<any[]>([])
const allGroups = ref<any[]>([])
const loading = ref(true)
const joiningId = ref<number | null>(null)
const toast = useToast()

const enrolledGroupIds = computed(() =>
  enrollments.value.filter((e) => e.status !== 'rejected').map((e) => e.group_id)
)

const availableGroups = computed(() =>
  allGroups.value.filter((g) => !enrolledGroupIds.value.includes(g.id))
)

onMounted(async () => {
  try {
    const [enr, grps] = await Promise.all([
      api.get('/api/v1/enrollments').then((r) => r.data || []),
      api.get('/api/v1/groups?page_size=100').then((r) => r.data.items || []),
    ])
    enrollments.value = enr
    allGroups.value = grps
  } finally {
    loading.value = false
  }
})

async function requestJoin(groupId: number) {
  joiningId.value = groupId
  try {
    const { data } = await api.post('/api/v1/enrollments', { group_id: groupId })
    enrollments.value.push({
      ...data,
      group_name: allGroups.value.find((g) => g.id === groupId)?.name,
    })
    toast.success('Enrollment requested')
  } catch (e: any) {
    toast.error(e.response?.data?.detail || 'Failed to request')
  } finally {
    joiningId.value = null
  }
}
</script>

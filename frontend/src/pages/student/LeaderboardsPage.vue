<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Leaderboards</h1>
    <div class="mt-6 flex gap-2">
      <button
        v-for="p in periods"
        :key="p"
        :class="[
          'rounded-xl px-4 py-2 text-sm font-medium',
          period === p ? 'bg-primary text-white' : 'bg-gray-100 text-text-secondary hover:bg-gray-200',
        ]"
        @click="period = p"
      >
        {{ p }}
      </button>
    </div>
    <div class="mt-6 overflow-x-auto rounded-2xl border bg-white">
      <table class="w-full">
        <thead class="border-b bg-gray-50">
          <tr>
            <th class="px-4 py-3 text-left text-sm font-medium text-text-secondary">Rank</th>
            <th class="px-4 py-3 text-left text-sm font-medium text-text-secondary">Name</th>
            <th class="px-4 py-3 text-right text-sm font-medium text-text-secondary">Coins</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="e in entries" :key="e.user_id" class="border-b last:border-0">
            <td class="px-4 py-3 font-semibold">#{{ e.rank }}</td>
            <td class="px-4 py-3">{{ e.full_name }}</td>
            <td class="px-4 py-3 text-right text-accent font-medium">{{ e.total_coins }}</td>
          </tr>
        </tbody>
      </table>
    </div>
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, watch, onMounted } from 'vue'
import { api } from '@/services/api'
import Loader from '@/components/ui/Loader.vue'

const periods = ['daily', 'weekly', 'monthly', 'all-time']
const period = ref('weekly')
const entries = ref<any[]>([])
const loading = ref(true)

async function fetchLeaderboard() {
  loading.value = true
  try {
    const { data } = await api.get(`/api/v1/leaderboards/${period.value}?limit=50`)
    entries.value = data.entries || []
  } finally {
    loading.value = false
  }
}

watch(period, fetchLeaderboard)
onMounted(fetchLeaderboard)
</script>

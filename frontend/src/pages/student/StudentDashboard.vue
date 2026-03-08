<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Student Dashboard</h1>
    <p class="mt-1 text-text-secondary">Your learning progress and rewards</p>

    <div class="mt-8 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
      <StatCard
        title="My Coins"
        :value="wallet?.total_balance ?? 0"
        :icon="CurrencyDollarIcon"
        variant="accent"
      />
      <StatCard
        title="My Rank"
        :value="rankDisplay"
        :icon="TrophyIcon"
      />
      <StatCard
        title="Groups"
        :value="groupCount"
        :icon="UsersIcon"
      />
    </div>

    <div class="mt-8 grid gap-6 lg:grid-cols-2">
      <div class="rounded-2xl border bg-white p-6 shadow-soft">
        <h2 class="font-semibold text-text-main">Recent Transactions</h2>
        <div v-if="loading" class="py-8">
          <Loader class="mx-auto h-8 w-8 text-primary" />
        </div>
        <div v-else-if="transactions.length === 0" class="py-8 text-center text-text-secondary">
          No transactions yet
        </div>
        <ul v-else class="mt-4 space-y-3">
          <li
            v-for="tx in transactions"
            :key="tx.id"
            class="flex justify-between rounded-xl border px-4 py-2"
          >
            <span>{{ tx.description || tx.type }}</span>
            <span :class="tx.amount >= 0 ? 'text-accent' : 'text-red-600'">
              {{ tx.amount >= 0 ? '+' : '' }}{{ tx.amount }}
            </span>
          </li>
        </ul>
      </div>
      <div class="rounded-2xl border bg-white p-6 shadow-soft">
        <h2 class="font-semibold text-text-main">Quick Actions</h2>
        <div class="mt-4 flex flex-wrap gap-3">
          <router-link
            to="/app/student/leaderboards"
            class="rounded-xl bg-primary/10 px-4 py-2 font-medium text-primary hover:bg-primary/20"
          >
            View Leaderboard
          </router-link>
          <router-link
            to="/app/student/shop"
            class="rounded-xl bg-accent/10 px-4 py-2 font-medium text-accent hover:bg-accent/20"
          >
            Browse Shop
          </router-link>
          <router-link
            to="/app/student/groups"
            class="rounded-xl bg-primary/10 px-4 py-2 font-medium text-primary hover:bg-primary/20"
          >
            Join Group
          </router-link>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { api } from '@/services/api'
import StatCard from '@/components/ui/StatCard.vue'
import Loader from '@/components/ui/Loader.vue'
import { CurrencyDollarIcon, TrophyIcon, UsersIcon } from '@heroicons/vue/24/outline'

const wallet = ref<any>(null)
const transactions = ref<any[]>([])
const leaderboard = ref<any[]>([])
const enrollments = ref<any[]>([])
const loading = ref(true)

const rankDisplay = computed(() => {
  if (!leaderboard.value.length) return '-'
  const me = leaderboard.value.find((e) => e.user_id === wallet.value?.user_id)
  return me ? `#${me.rank}` : '-'
})

const groupCount = computed(() => {
  return enrollments.value.filter((e) => e.status === 'approved').length
})

onMounted(async () => {
  try {
    const [w, txRes, lbRes, enRes] = await Promise.all([
      api.get('/api/v1/wallet').then((r) => r.data),
      api.get('/api/v1/wallet/transactions?page_size=5').then((r) => r.data),
      api.get('/api/v1/leaderboards/all-time?limit=50').then((r) => r.data.entries),
      api.get('/api/v1/enrollments').then((r) => r.data),
    ])
    wallet.value = w
    transactions.value = txRes.items || []
    leaderboard.value = lbRes || []
    enrollments.value = enRes || []
  } catch {
    wallet.value = { total_balance: 0 }
    transactions.value = []
    leaderboard.value = []
    enrollments.value = []
  } finally {
    loading.value = false
  }
})
</script>

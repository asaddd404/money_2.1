<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">My Wallet</h1>
    <div class="mt-6 rounded-2xl border bg-gradient-to-br from-primary/10 to-accent/10 p-8">
      <div class="flex items-center gap-4">
        <div class="rounded-xl bg-accent/20 p-4">
          <CurrencyDollarIcon class="h-12 w-12 text-accent" />
        </div>
        <div>
          <p class="text-text-secondary">Available Balance</p>
          <p class="text-4xl font-bold text-accent">{{ wallet?.available_balance ?? 0 }} coins</p>
          <p class="mt-1 text-sm text-text-secondary">Held: {{ wallet?.held_balance ?? 0 }} coins</p>
        </div>
      </div>
    </div>
    <router-link
      to="/app/student/transactions"
      class="mt-4 inline-block text-primary hover:underline"
    >
      View transaction history →
    </router-link>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import { CurrencyDollarIcon } from '@heroicons/vue/24/outline'

const wallet = ref<any>(null)

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/wallet')
    wallet.value = data
  } catch {
    wallet.value = { available_balance: 0, held_balance: 0 }
  }
})
</script>

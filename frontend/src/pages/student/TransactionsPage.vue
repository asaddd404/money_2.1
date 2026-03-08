<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Transactions</h1>
    <div class="mt-6 overflow-x-auto rounded-2xl border bg-white">
      <table class="w-full">
        <thead class="border-b bg-gray-50">
          <tr>
            <th class="px-4 py-3 text-left text-sm font-medium text-text-secondary">Date</th>
            <th class="px-4 py-3 text-left text-sm font-medium text-text-secondary">Description</th>
            <th class="px-4 py-3 text-right text-sm font-medium text-text-secondary">Amount</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="tx in transactions" :key="tx.id" class="border-b last:border-0">
            <td class="px-4 py-3 text-sm">{{ formatDate(tx.created_at) }}</td>
            <td class="px-4 py-3 text-sm">{{ tx.description || tx.type }}</td>
            <td class="px-4 py-3 text-right font-medium" :class="tx.amount >= 0 ? 'text-accent' : 'text-red-600'">
              {{ tx.amount >= 0 ? '+' : '' }}{{ tx.amount }}
            </td>
          </tr>
        </tbody>
      </table>
      <div v-if="loading" class="py-12 text-center">
        <Loader class="mx-auto h-8 w-8 text-primary" />
      </div>
      <div v-else-if="transactions.length === 0" class="py-12 text-center text-text-secondary">
        No transactions yet
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import Loader from '@/components/ui/Loader.vue'

const transactions = ref<any[]>([])
const loading = ref(true)

function formatDate(s: string) {
  return new Date(s).toLocaleDateString()
}

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/wallet/transactions?page_size=50')
    transactions.value = data.items || []
  } finally {
    loading.value = false
  }
})
</script>

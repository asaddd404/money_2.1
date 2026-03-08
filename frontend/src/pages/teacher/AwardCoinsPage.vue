<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Award Coins</h1>
    <div class="mt-6 max-w-md rounded-2xl border bg-white p-6 shadow-soft">
      <form @submit.prevent="submit">
        <Input v-model="studentId" label="Student ID" type="number" placeholder="User ID" required />
        <Input v-model="amount" label="Amount" type="number" placeholder="Coins" required />
        <Input v-model="reason" label="Reason" placeholder="e.g. Great homework" required />
        <Button type="submit" class="mt-4" :loading="loading">Award Coins</Button>
      </form>
      <p v-if="error" class="mt-2 text-sm text-red-500">{{ error }}</p>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { api } from '@/services/api'
import { useToast } from '@/composables/useToast'
import Input from '@/components/ui/Input.vue'
import Button from '@/components/ui/Button.vue'

const studentId = ref('')
const amount = ref('')
const reason = ref('')
const loading = ref(false)
const error = ref('')
const toast = useToast()

async function submit() {
  error.value = ''
  loading.value = true
  try {
    await api.post('/api/v1/awards', {
      student_id: parseInt(studentId.value, 10),
      amount: parseFloat(amount.value),
      reason: reason.value,
    })
    toast.success('Coins awarded!')
    studentId.value = ''
    amount.value = ''
    reason.value = ''
  } catch (e: any) {
    error.value = e.response?.data?.detail || 'Failed to award'
  } finally {
    loading.value = false
  }
}
</script>

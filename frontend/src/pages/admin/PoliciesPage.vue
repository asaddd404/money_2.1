<template>
  <div>
    <h1 class="text-2xl font-bold text-text-main">Teacher Policies</h1>
    <div class="mt-6 space-y-4">
      <div
        v-for="p in policies"
        :key="p.id"
        class="rounded-2xl border bg-white p-6 shadow-soft"
      >
        <h3 class="font-semibold">{{ p.key }}</h3>
        <p class="text-sm text-text-secondary">{{ p.description }}</p>
        <div class="mt-4 flex items-center gap-2">
          <input
            v-model="p.value"
            class="rounded-xl border px-4 py-2"
            @change="updatePolicy(p)"
          />
        </div>
      </div>
    </div>
    <div v-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { api } from '@/services/api'
import { useToast } from '@/composables/useToast'
import Loader from '@/components/ui/Loader.vue'

const policies = ref<any[]>([])
const loading = ref(true)
const toast = useToast()

onMounted(async () => {
  try {
    const { data } = await api.get('/api/v1/policies')
    policies.value = data || []
  } finally {
    loading.value = false
  }
})

async function updatePolicy(p: any) {
  try {
    await api.patch(`/api/v1/policies/${p.key}`, { value: p.value })
    toast.success('Policy updated')
  } catch {
    toast.error('Failed to update')
  }
}
</script>

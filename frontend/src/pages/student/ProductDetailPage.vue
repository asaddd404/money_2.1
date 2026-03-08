<template>
  <div>
    <router-link to="/app/student/shop" class="text-primary hover:underline">← Back to Shop</router-link>
    <div v-if="product" class="mt-6 rounded-2xl border bg-white p-8 shadow-soft">
      <div class="flex flex-col lg:flex-row gap-8">
        <div class="flex-1">
          <div class="h-48 rounded-xl bg-primary/10 flex items-center justify-center">
            <ShoppingBagIcon class="h-24 w-24 text-primary" />
          </div>
          <h1 class="mt-6 text-2xl font-bold text-text-main">{{ product.name }}</h1>
          <p class="mt-2 text-text-secondary">{{ product.description || 'No description' }}</p>
          <p class="mt-4 text-2xl font-bold text-accent">{{ product.price }} coins</p>
          <p class="mt-1 text-sm text-text-secondary">Stock: {{ product.stock }}</p>
        </div>
        <div class="w-full lg:w-80">
          <div class="rounded-xl border p-6">
            <h3 class="font-semibold">Place Order</h3>
            <Input
              v-model="quantity"
              label="Quantity"
              type="number"
              :error="orderError"
            />
            <p class="mt-2 text-sm text-text-secondary">Total: {{ totalCost }} coins</p>
            <Button
              class="mt-4 w-full"
              :loading="ordering"
              :disabled="!canOrder"
              @click="placeOrder"
            >
              Place Order
            </Button>
          </div>
          <div v-if="authStore.isStudent" class="mt-6">
            <h3 class="font-semibold">Leave a Review</h3>
            <select v-model="reviewRating" class="mt-2 w-full rounded-xl border px-4 py-2">
              <option :value="1">1 star</option>
              <option :value="2">2 stars</option>
              <option :value="3">3 stars</option>
              <option :value="4">4 stars</option>
              <option :value="5">5 stars</option>
            </select>
            <textarea
              v-model="reviewComment"
              class="mt-2 w-full rounded-xl border px-4 py-2"
              rows="3"
              placeholder="Your review..."
            />
            <Button class="mt-2" size="sm" :loading="reviewing" @click="submitReview">
              Submit Review
            </Button>
          </div>
        </div>
      </div>
    </div>
    <div v-else-if="loading" class="py-12 text-center">
      <Loader class="mx-auto h-8 w-8 text-primary" />
    </div>
    <div v-else class="py-12 text-center text-text-secondary">Product not found</div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import { api } from '@/services/api'
import { useAuthStore } from '@/stores/auth'
import { useToast } from '@/composables/useToast'
import { ShoppingBagIcon } from '@heroicons/vue/24/outline'
import Input from '@/components/ui/Input.vue'
import Button from '@/components/ui/Button.vue'
import Loader from '@/components/ui/Loader.vue'

const route = useRoute()
const authStore = useAuthStore()
const toast = useToast()

const product = ref<any>(null)
const loading = ref(true)
const quantity = ref('1')
const ordering = ref(false)
const orderError = ref('')
const reviewRating = ref(5)
const reviewComment = ref('')
const reviewing = ref(false)

const totalCost = computed(() => {
  const q = parseInt(quantity.value, 10)
  return (product.value?.price || 0) * (isNaN(q) ? 0 : q)
})

const canOrder = computed(() => {
  const q = parseInt(quantity.value, 10)
  return product.value && q > 0 && q <= product.value.stock
})

onMounted(async () => {
  try {
    const { data } = await api.get(`/api/v1/products/${route.params.id}`)
    product.value = data
  } finally {
    loading.value = false
  }
})

async function placeOrder() {
  if (!canOrder.value) return
  orderError.value = ''
  ordering.value = true
  try {
    await api.post('/api/v1/orders', {
      items: [{ product_id: product.value.id, quantity: parseInt(quantity.value, 10) }],
    })
    toast.success('Order placed!')
    product.value.stock -= parseInt(quantity.value, 10)
  } catch (e: any) {
    orderError.value = e.response?.data?.detail || 'Order failed'
  } finally {
    ordering.value = false
  }
}

async function submitReview() {
  reviewing.value = true
  try {
    await api.post('/api/v1/reviews', {
      product_id: product.value.id,
      rating: reviewRating.value,
      comment: reviewComment.value || undefined,
    })
    toast.success('Review submitted!')
  } catch {
    toast.error('Failed to submit review')
  } finally {
    reviewing.value = false
  }
}
</script>

<template>
  <div
    class="rounded-2xl border bg-white p-6 shadow-soft transition hover:shadow-lg"
  >
    <div class="flex items-center gap-3">
      <div
        :class="[
          'rounded-xl p-3',
          iconBgClass,
        ]"
      >
        <component :is="icon" class="h-6 w-6" :class="iconColorClass" />
      </div>
      <div>
        <p class="text-sm text-text-secondary">{{ title }}</p>
        <p class="text-2xl font-bold text-text-main">{{ value }}</p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import type { Component } from 'vue'
import { computed } from 'vue'

const props = withDefaults(
  defineProps<{
    title: string
    value: string | number
    icon: Component
    variant?: 'primary' | 'accent'
  }>(),
  { variant: 'primary' }
)

const iconBgClass = computed(() =>
  props.variant === 'accent' ? 'bg-accent/10' : 'bg-primary/10'
)
const iconColorClass = computed(() =>
  props.variant === 'accent' ? 'text-accent' : 'text-primary'
)
</script>

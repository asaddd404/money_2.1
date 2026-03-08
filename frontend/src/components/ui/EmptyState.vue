<template>
  <div class="flex flex-col items-center justify-center rounded-2xl border-2 border-dashed border-gray-200 bg-gray-50/50 py-12 px-6">
    <div class="rounded-full bg-primary/10 p-4">
      <component :is="icon" class="h-10 w-10 text-primary" />
    </div>
    <h3 class="mt-4 text-lg font-semibold text-text-main">{{ title }}</h3>
    <p class="mt-2 text-center text-sm text-text-secondary">{{ description }}</p>
    <slot name="action" />
  </div>
</template>

<script setup lang="ts">
import type { Component } from 'vue'
import { UsersIcon } from '@heroicons/vue/24/outline'

withDefaults(
  defineProps<{
    title?: string
    description?: string
    icon?: Component
  }>(),
  {
    title: 'No data',
    description: 'Get started by creating something.',
    icon: UsersIcon,
  }
)
</script>

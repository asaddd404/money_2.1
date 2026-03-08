<template>
  <span
    :class="[
      'inline-flex items-center rounded-full px-2.5 py-0.5 text-xs font-medium',
      variantClass,
    ]"
  >
    <slot />
  </span>
</template>

<script setup lang="ts">
withDefaults(
  defineProps<{
    variant?: 'primary' | 'accent' | 'success' | 'warning' | 'error' | 'gray'
  }>(),
  { variant: 'gray' }
)

const variantClass = {
  primary: 'bg-primary/10 text-primary',
  accent: 'bg-accent/10 text-accent',
  success: 'bg-accent/10 text-accent',
  warning: 'bg-amber-100 text-amber-800',
  error: 'bg-red-100 text-red-800',
  gray: 'bg-gray-100 text-text-secondary',
}
</script>

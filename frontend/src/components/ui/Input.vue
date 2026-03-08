<template>
  <div class="w-full">
    <label v-if="label" class="mb-1.5 block text-sm font-medium text-text-main">
      {{ label }}
    </label>
    <input
      :type="type"
      :value="modelValue"
      :placeholder="placeholder"
      :disabled="disabled"
      :class="[
        'w-full rounded-xl border border-gray-300 px-4 py-2.5 text-text-main placeholder:text-text-secondary focus:border-primary focus:ring-2 focus:ring-primary/20 outline-none transition disabled:bg-gray-100',
        error ? 'border-red-500 focus:border-red-500 focus:ring-red-500/20' : '',
      ]"
      @input="$emit('update:modelValue', ($event.target as HTMLInputElement).value)"
    />
    <p v-if="error" class="mt-1 text-sm text-red-500">{{ error }}</p>
  </div>
</template>

<script setup lang="ts">
withDefaults(
  defineProps<{
    modelValue?: string
    label?: string
    type?: string
    placeholder?: string
    disabled?: boolean
    error?: string
  }>(),
  {
    modelValue: '',
    type: 'text',
    placeholder: '',
    disabled: false,
  }
)

defineEmits<{ (e: 'update:modelValue', v: string): void }>()
</script>

<template>
  <div class="min-h-screen bg-background">
    <Sidebar v-model:open="sidebarOpen" />
    <div class="lg:pl-64">
      <Topbar @toggle-sidebar="sidebarOpen = !sidebarOpen" />
      <main class="p-4 lg:p-6">
        <router-view />
      </main>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import Sidebar from './Sidebar.vue'
import Topbar from './Topbar.vue'

const sidebarOpen = ref(false)
</script>

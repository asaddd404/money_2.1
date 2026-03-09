<template>
  <div>
    <div
      v-if="open"
      class="fixed inset-0 z-40 bg-black/50 lg:hidden"
      @click="open = false"
    />
    <aside
      :class="[
        'fixed left-0 top-0 z-50 h-full w-64 transform bg-primary-dark text-white transition-transform duration-200 lg:translate-x-0',
        open ? 'translate-x-0' : '-translate-x-full',
      ]"
    >
      <div class="flex h-16 items-center justify-between border-b border-primary-light/20 px-4">
        <router-link to="/app" class="text-xl font-bold">EduNation Academy</router-link>
      </div>
      <nav class="space-y-1 p-4">
        <router-link
          to="/app/dashboard"
          class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
          active-class="bg-primary-light/20"
        >
          <ChartBarIcon class="h-5 w-5" />
          Dashboard
        </router-link>
        <router-link
          to="/app/profile"
          class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
          active-class="bg-primary-light/20"
        >
          <UserIcon class="h-5 w-5" />
          Profile
        </router-link>

        <!-- STUDENT -->
        <template v-if="authStore.isStudent">
          <router-link
            to="/app/student/wallet"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <CurrencyDollarIcon class="h-5 w-5" />
            My Wallet
          </router-link>
          <router-link
            to="/app/student/groups"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <UsersIcon class="h-5 w-5" />
            My Groups
          </router-link>
          <router-link
            to="/app/student/leaderboards"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <TrophyIcon class="h-5 w-5" />
            Leaderboards
          </router-link>
          <router-link
            to="/app/student/shop"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <ShoppingBagIcon class="h-5 w-5" />
            Shop
          </router-link>
          <router-link
            to="/app/student/orders"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <ShoppingCartIcon class="h-5 w-5" />
            My Orders
          </router-link>
        </template>

        <!-- TEACHER -->
        <template v-if="authStore.isTeacher">
          <router-link
            to="/app/teacher/groups"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <UsersIcon class="h-5 w-5" />
            My Groups
          </router-link>
          <router-link
            to="/app/teacher/enrollments"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <UserPlusIcon class="h-5 w-5" />
            Enrollments
            <span v-if="pendingEnrollments > 0" class="ml-auto rounded-full bg-red-500 px-1.5 py-0.5 text-xs font-bold text-white">
              {{ pendingEnrollments }}
            </span>
          </router-link>
          <router-link
            to="/app/teacher/award"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <CurrencyDollarIcon class="h-5 w-5" />
            Award Coins
          </router-link>
        </template>

        <!-- MANAGER -->
        <template v-if="authStore.isManager || authStore.isAdmin">
          <div class="pt-2 pb-1 px-4 text-xs font-semibold uppercase tracking-wider text-white/40">Management</div>
          <router-link
            to="/app/manager/groups"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <UsersIcon class="h-5 w-5" />
            Groups
          </router-link>
          <router-link
            to="/app/manager/products"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <ShoppingBagIcon class="h-5 w-5" />
            Products
          </router-link>
          <router-link
            to="/app/manager/orders"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <ShoppingCartIcon class="h-5 w-5" />
            Orders
          </router-link>
          <router-link
            to="/app/manager/create-user"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <UserPlusIcon class="h-5 w-5" />
            Create User
          </router-link>
        </template>

        <!-- ADMIN -->
        <template v-if="authStore.isAdmin">
          <div class="pt-2 pb-1 px-4 text-xs font-semibold uppercase tracking-wider text-white/40">Admin</div>
          <router-link
            to="/app/admin/users"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <UsersIcon class="h-5 w-5" />
            Users
          </router-link>
          <router-link
            to="/app/admin/policies"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <CogIcon class="h-5 w-5" />
            Policies
          </router-link>
          <router-link
            to="/app/admin/audit"
            class="flex items-center gap-3 rounded-xl px-4 py-3 transition hover:bg-primary-light/10"
            active-class="bg-primary-light/20"
          >
            <DocumentTextIcon class="h-5 w-5" />
            Audit Logs
          </router-link>
        </template>
      </nav>

      <!-- Logout -->
      <div class="absolute bottom-0 left-0 right-0 border-t border-primary-light/20 p-4">
        <button
          @click="logout"
          class="flex w-full items-center gap-3 rounded-xl px-4 py-3 text-white/70 transition hover:bg-red-500/20 hover:text-white"
        >
          <ArrowRightOnRectangleIcon class="h-5 w-5" />
          Logout
        </button>
      </div>
    </aside>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import { api } from '@/services/api'
import {
  ChartBarIcon,
  UserIcon,
  CurrencyDollarIcon,
  UsersIcon,
  TrophyIcon,
  ShoppingBagIcon,
  ShoppingCartIcon,
  UserPlusIcon,
  CogIcon,
  DocumentTextIcon,
  ArrowRightOnRectangleIcon,
} from '@heroicons/vue/24/outline'

const open = defineModel<boolean>('open', { default: false })
const authStore = useAuthStore()
const router = useRouter()
const pendingEnrollments = ref(0)

async function loadPendingEnrollments() {
  if (!authStore.isTeacher) return
  try {
    const { data } = await api.get('/api/v1/enrollments?mine_only=false')
    pendingEnrollments.value = (data || []).filter((e: any) => e.status === 'pending').length
  } catch {
    // ignore
  }
}

async function logout() {
  const refreshToken = localStorage.getItem('refresh_token')
  if (refreshToken) {
    try {
      await api.post('/api/v1/auth/logout', { refresh_token: refreshToken })
    } catch { /* ignore */ }
  }
  authStore.logout()
  router.push('/login')
}

onMounted(loadPendingEnrollments)
</script>
import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '@/stores/auth'
import Layout from '@/components/layout/Layout.vue'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      name: 'landing',
      component: () => import('@/pages/public/LandingPage.vue'),
      meta: { public: true },
    },
    {
      path: '/login',
      name: 'login',
      component: () => import('@/pages/public/LoginPage.vue'),
      meta: { public: true },
    },
    {
      path: '/register',
      name: 'register',
      component: () => import('@/pages/public/RegisterPage.vue'),
      meta: { public: true },
    },
    {
      path: '/app',
      component: Layout,
      meta: { requiresAuth: true },
      children: [
        {
          path: '',
          redirect: () => {
            const auth = useAuthStore()
            if (auth.isStudent) return '/app/student'
            if (auth.isTeacher) return '/app/teacher'
            if (auth.isManager) return '/app/manager'
            if (auth.isAdmin) return '/app/admin'
            return '/app/student'
          },
        },
        {
          path: 'dashboard',
          component: () => import('@/pages/common/DashboardPage.vue'),
        },
        {
          path: 'profile',
          component: () => import('@/pages/common/ProfilePage.vue'),
        },

        // STUDENT
        {
          path: 'student',
          redirect: '/app/student/dashboard',
          children: [
            { path: 'dashboard', component: () => import('@/pages/student/StudentDashboard.vue') },
            { path: 'wallet', component: () => import('@/pages/student/WalletPage.vue') },
            { path: 'transactions', component: () => import('@/pages/student/TransactionsPage.vue') },
            { path: 'groups', component: () => import('@/pages/student/MyGroupsPage.vue') },
            { path: 'leaderboards', component: () => import('@/pages/student/LeaderboardsPage.vue') },
            { path: 'shop', component: () => import('@/pages/student/ShopPage.vue') },
            { path: 'shop/:id', component: () => import('@/pages/student/ProductDetailPage.vue') },
            { path: 'orders', component: () => import('@/pages/student/OrdersPage.vue') },
          ],
        },

        // TEACHER
        {
          path: 'teacher',
          redirect: '/app/teacher/dashboard',
          children: [
            { path: 'dashboard', component: () => import('@/pages/teacher/TeacherDashboard.vue') },
            { path: 'groups', component: () => import('@/pages/teacher/MyGroupsPage.vue') },
            { path: 'enrollments', component: () => import('@/pages/teacher/EnrollmentRequestsPage.vue') },
            { path: 'award', component: () => import('@/pages/teacher/AwardCoinsPage.vue') },
          ],
        },

        // MANAGER
        {
          path: 'manager',
          redirect: '/app/manager/dashboard',
          children: [
            { path: 'dashboard', component: () => import('@/pages/manager/ManagerDashboard.vue') },
            { path: 'groups', component: () => import('@/pages/manager/GroupsManagementPage.vue') },
            { path: 'products', component: () => import('@/pages/manager/ProductsManagementPage.vue') },
            { path: 'orders', component: () => import('@/pages/manager/OrdersManagementPage.vue') },
            { path: 'create-user', component: () => import('@/pages/manager/CreateUserPage.vue') },
          ],
        },

        // ADMIN
        {
          path: 'admin',
          redirect: '/app/admin/dashboard',
          children: [
            { path: 'dashboard', component: () => import('@/pages/admin/AdminDashboard.vue') },
            { path: 'users', component: () => import('@/pages/admin/UsersManagementPage.vue') },
            { path: 'policies', component: () => import('@/pages/admin/PoliciesPage.vue') },
            { path: 'audit', component: () => import('@/pages/admin/AuditLogsPage.vue') },
            { path: 'create-user', component: () => import('@/pages/manager/CreateUserPage.vue') },
          ],
        },
      ],
    },
  ],
})

router.beforeEach(async (to, _from, next) => {
  const auth = useAuthStore()
  if (to.meta.public) {
    if (auth.isAuthenticated && (to.name === 'login' || to.name === 'register')) {
      next('/app')
    } else {
      next()
    }
  } else if (to.meta.requiresAuth && !auth.isAuthenticated) {
    next('/login')
  } else {
    next()
  }
})

export default router

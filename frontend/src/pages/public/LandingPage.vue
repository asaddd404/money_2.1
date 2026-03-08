<template>
  <div class="min-h-screen bg-gradient-to-br from-primary/5 via-background to-accent/5">
    <header class="border-b bg-white/80 backdrop-blur">
      <div class="mx-auto flex h-16 max-w-7xl items-center justify-between px-4">
        <router-link to="/" class="text-xl font-bold text-primary">
          EduNation Academy
        </router-link>
        <nav class="flex items-center gap-4">
          <router-link
            to="/login"
            class="rounded-xl px-4 py-2 text-text-main hover:bg-primary/5 hover:text-primary"
          >
            Sign In
          </router-link>
          <router-link
            to="/register"
            class="btn-primary"
          >
            Get Started
          </router-link>
        </nav>
      </div>
    </header>

    <main>
      <section class="mx-auto max-w-7xl px-4 py-20 lg:py-28">
        <div class="flex flex-col items-center text-center lg:flex-row lg:text-left">
          <div class="flex-1">
            <h1 class="text-4xl font-extrabold tracking-tight text-text-main sm:text-5xl lg:text-6xl">
              Empowering Students Through
              <span class="bg-gradient-to-r from-primary to-accent bg-clip-text text-transparent">
                Learning, Rewards, and Progress
              </span>
            </h1>
            <p class="mt-6 max-w-2xl text-lg text-text-secondary">
              A modern academy platform where students earn coins, compete on leaderboards,
              and redeem rewards. Teachers motivate through recognition. Managers oversee operations.
            </p>
            <div class="mt-10 flex flex-wrap gap-4">
              <router-link to="/register" class="btn-primary flex items-center gap-2">
                Get Started
              </router-link>
              <router-link to="/login" class="flex items-center gap-2 rounded-xl border-2 border-primary px-6 py-2.5 font-semibold text-primary hover:bg-primary/5">
                Sign In
              </router-link>
              <a
                href="#features"
                class="flex items-center gap-2 rounded-xl px-6 py-2.5 font-semibold text-text-secondary hover:text-primary"
              >
                Explore Features
              </a>
            </div>
          </div>
          <div class="mt-12 lg:mt-0 lg:ml-12">
            <div class="rounded-2xl border bg-white p-8 shadow-soft">
              <div class="flex gap-4">
                <div class="rounded-xl bg-primary/10 p-4">
                  <TrophyIcon class="h-12 w-12 text-primary" />
                </div>
                <div class="rounded-xl bg-accent/10 p-4">
                  <CurrencyDollarIcon class="h-12 w-12 text-accent" />
                </div>
                <div class="rounded-xl bg-primary/10 p-4">
                  <UsersIcon class="h-12 w-12 text-primary" />
                </div>
              </div>
              <p class="mt-4 text-sm text-text-secondary">
                Dashboard preview: Track coins, rankings, and achievements
              </p>
            </div>
          </div>
        </div>
      </section>

      <section id="features" class="border-t bg-white py-20">
        <div class="mx-auto max-w-7xl px-4">
          <h2 class="text-center text-3xl font-bold text-text-main">Features</h2>
          <p class="mx-auto mt-4 max-w-2xl text-center text-text-secondary">
            Everything you need for a gamified learning experience
          </p>
          <div class="mt-16 grid gap-8 sm:grid-cols-2 lg:grid-cols-4">
            <div class="rounded-2xl border p-6 shadow-soft">
              <CurrencyDollarIcon class="h-10 w-10 text-accent" />
              <h3 class="mt-4 font-semibold text-text-main">Coins & Rewards</h3>
              <p class="mt-2 text-sm text-text-secondary">Students earn coins for achievements and spend in the shop</p>
            </div>
            <div class="rounded-2xl border p-6 shadow-soft">
              <TrophyIcon class="h-10 w-10 text-primary" />
              <h3 class="mt-4 font-semibold text-text-main">Leaderboards</h3>
              <p class="mt-2 text-sm text-text-secondary">Daily, weekly, monthly, and all-time rankings</p>
            </div>
            <div class="rounded-2xl border p-6 shadow-soft">
              <UsersIcon class="h-10 w-10 text-primary" />
              <h3 class="mt-4 font-semibold text-text-main">Groups</h3>
              <p class="mt-2 text-sm text-text-secondary">Join groups, request enrollment, learn together</p>
            </div>
            <div class="rounded-2xl border p-6 shadow-soft">
              <ShoppingBagIcon class="h-10 w-10 text-accent" />
              <h3 class="mt-4 font-semibold text-text-main">Rewards Shop</h3>
              <p class="mt-2 text-sm text-text-secondary">Redeem coins for products and perks</p>
            </div>
          </div>
        </div>
      </section>

      <section class="py-20">
        <div class="mx-auto max-w-7xl px-4">
          <h2 class="text-center text-3xl font-bold text-text-main">Roles</h2>
          <div class="mt-12 grid gap-6 sm:grid-cols-2 lg:grid-cols-4">
            <div class="rounded-2xl border bg-white p-6">
              <h3 class="font-semibold text-primary">Student</h3>
              <p class="mt-2 text-sm text-text-secondary">Earn coins, join groups, climb leaderboards, shop rewards</p>
            </div>
            <div class="rounded-2xl border bg-white p-6">
              <h3 class="font-semibold text-primary">Teacher</h3>
              <p class="mt-2 text-sm text-text-secondary">Manage groups, approve enrollments, award coins</p>
            </div>
            <div class="rounded-2xl border bg-white p-6">
              <h3 class="font-semibold text-primary">Manager</h3>
              <p class="mt-2 text-sm text-text-secondary">Manage groups, products, orders, students</p>
            </div>
            <div class="rounded-2xl border bg-white p-6">
              <h3 class="font-semibold text-primary">Admin</h3>
              <p class="mt-2 text-sm text-text-secondary">Full system access, policies, audit logs</p>
            </div>
          </div>
        </div>
      </section>
    </main>

    <footer class="border-t bg-white py-12">
      <div class="mx-auto max-w-7xl px-4 text-center text-sm text-text-secondary">
        EduNation Academy &copy; {{ new Date().getFullYear() }} — Empowering Students Through Learning
      </div>
    </footer>
  </div>
</template>

<script setup lang="ts">
import {
  TrophyIcon,
  CurrencyDollarIcon,
  UsersIcon,
  ShoppingBagIcon,
} from '@heroicons/vue/24/outline'
</script>

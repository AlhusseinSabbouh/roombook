<script setup>
import { watch } from 'vue'
import { useRouter } from 'vue-router'
import { forget, session } from '@/stores/session'

const router = useRouter()

// After signing out, or when the server no longer knows the token.
watch(
  () => session.token,
  (token) => {
    if (!token) router.push({ name: 'sign-in' })
  },
)
</script>

<template>
  <header class="top">
    <h1>RoomBook</h1>
    <nav v-if="session.token">
      <RouterLink :to="{ name: 'board' }">Board</RouterLink>
      <RouterLink :to="{ name: 'my-bookings' }">My bookings</RouterLink>
      <RouterLink :to="{ name: 'report' }">Report</RouterLink>
      <button @click="forget">Sign out {{ session.user.name }}</button>
    </nav>
  </header>
  <main>
    <RouterView />
  </main>
</template>

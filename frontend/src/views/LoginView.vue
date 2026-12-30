<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { signIn } from '@/services/api'
import { remember } from '@/stores/session'

const router = useRouter()
const people = ['sara', 'omar', 'lina']
const username = ref('sara')
const password = ref('demo12345')
const problem = ref('')

async function send() {
  problem.value = ''
  try {
    remember(await signIn(username.value, password.value))
    router.push({ name: 'board' })
  } catch (error) {
    problem.value = error.message
  }
}
</script>

<template>
  <form class="card sign-in" @submit.prevent="send">
    <h2>Who are you?</h2>
    <label>
      Name
      <select v-model="username">
        <option v-for="name in people" :key="name">{{ name }}</option>
      </select>
    </label>
    <label>
      Password
      <input v-model="password" type="password" required />
    </label>
    <p v-if="problem" class="problem" role="alert">{{ problem }}</p>
    <button class="main">Sign in</button>
  </form>
</template>

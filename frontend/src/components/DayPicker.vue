<script setup>
import { longDay, moveDay } from '@/services/time'

const day = defineModel({ type: String, required: true })
</script>

<template>
  <div class="day">
    <button aria-label="Day before" @click="day = moveDay(day, -1)">&larr;</button>
    <h2>{{ longDay(day) }}</h2>
    <button aria-label="Next day" @click="day = moveDay(day, 1)">&rarr;</button>
    <input v-model.lazy="day" type="date" required aria-label="Choose a day" />
  </div>
</template>

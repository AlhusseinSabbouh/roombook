<script setup>
import { ref, watch } from 'vue'
import DayPicker from '@/components/DayPicker.vue'
import { getReport } from '@/services/api'
import { today } from '@/services/time'

const day = ref(today())
const kind = ref('day')
const rows = ref([])
const problem = ref('')

async function load() {
  problem.value = ''
  try {
    rows.value = await getReport(kind.value, day.value)
  } catch (error) {
    rows.value = []
    problem.value = error.message
  }
}

watch([day, kind], load, { immediate: true })
</script>

<template>
  <DayPicker v-model="day" />
  <div class="choice" role="group" aria-label="Report">
    <button :class="{ main: kind === 'day' }" @click="kind = 'day'">This day</button>
    <button :class="{ main: kind === 'week' }" @click="kind = 'week'">The whole week</button>
  </div>
  <p v-if="problem" class="problem" role="alert">{{ problem }}</p>
  <table v-else>
    <thead>
      <tr>
        <th>Room</th>
        <th>Meetings</th>
        <th>Minutes</th>
        <th>Average minutes</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="row in rows" :key="row.room">
        <td>{{ row.room }}</td>
        <td>{{ row.meetings }}</td>
        <td>{{ row.minutes }}</td>
        <td>{{ row.average }}</td>
      </tr>
    </tbody>
  </table>
</template>

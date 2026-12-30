<script setup>
import { onMounted, ref } from 'vue'
import { getMyBookings, renameBooking } from '@/services/api'
import { longDay } from '@/services/time'

const bookings = ref([])
const renaming = ref(null) // The id of the booking that is being renamed.
const title = ref('')
const problem = ref('')

async function attempt(action) {
  problem.value = ''
  try {
    await action()
    bookings.value = await getMyBookings()
  } catch (error) {
    problem.value = error.message
  }
}

function startRename(booking) {
  renaming.value = booking.id
  title.value = booking.title
}

const rename = (booking) =>
  attempt(async () => {
    await renameBooking(booking.id, title.value)
    renaming.value = null
  })

onMounted(() => attempt(() => {}))
</script>

<template>
  <h2>My bookings</h2>
  <p v-if="problem" class="problem" role="alert">{{ problem }}</p>
  <table>
    <thead>
      <tr>
        <th>Day</th>
        <th>Time</th>
        <th>Room</th>
        <th>Title</th>
        <th></th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="booking in bookings" :key="booking.id">
        <td>{{ longDay(booking.date) }}</td>
        <td>{{ booking.start }} to {{ booking.end }}</td>
        <td>{{ booking.room_name }}</td>
        <template v-if="renaming === booking.id">
          <td><input v-model="title" maxlength="60" aria-label="New title" /></td>
          <td class="actions"><button class="main" @click="rename(booking)">Save</button></td>
        </template>
        <template v-else>
          <td>{{ booking.title }}</td>
          <td class="actions"><button @click="startRename(booking)">Rename</button></td>
        </template>
      </tr>
    </tbody>
  </table>
</template>

<script setup>
import { computed, onMounted, ref, watch } from 'vue'
import BookDialog from '@/components/BookDialog.vue'
import DayPicker from '@/components/DayPicker.vue'
import RepairDialog from '@/components/RepairDialog.vue'
import RoomRow from '@/components/RoomRow.vue'
import { finishRepair, getBookings, getHours, getRooms } from '@/services/api'
import { minutes, today } from '@/services/time'

const day = ref(today())
const hours = ref({ opens: '08:00', closes: '18:00' })
const rooms = ref([])
const bookings = ref([])
const roomToBook = ref(null)
const roomToRepair = ref(null)
const problem = ref('')

const marks = computed(() => {
  const first = minutes(hours.value.opens) / 60
  const last = minutes(hours.value.closes) / 60
  return Array.from({ length: last - first }, (_, i) => `${String(first + i).padStart(2, '0')}:00`)
})

async function load() {
  problem.value = ''
  try {
    ;[hours.value, rooms.value, bookings.value] = await Promise.all([
      getHours(),
      getRooms(),
      getBookings(day.value),
    ])
  } catch (error) {
    problem.value = error.message
  }
}

async function repaired(room) {
  try {
    await finishRepair(room.id)
    await load()
  } catch (error) {
    problem.value = error.message
  }
}

const bookingsOf = (room) => bookings.value.filter((booking) => booking.room === room.id)

onMounted(load)
watch(day, load)
</script>

<template>
  <DayPicker v-model="day" />
  <p v-if="problem" class="problem" role="alert">{{ problem }}</p>
  <section class="board" aria-label="Rooms">
    <div class="scale" aria-hidden="true">
      <span v-for="mark in marks" :key="mark">{{ mark }}</span>
    </div>
    <RoomRow
      v-for="room in rooms"
      :key="room.id"
      :room="room"
      :bookings="bookingsOf(room)"
      :hours="hours"
      :day="day"
      @book="roomToBook = room"
      @repair="roomToRepair = room"
      @repaired="repaired(room)"
    />
  </section>
  <BookDialog
    v-if="roomToBook"
    :room="roomToBook"
    :day="day"
    @close="roomToBook = null"
    @saved="load"
  />
  <RepairDialog v-if="roomToRepair" :room="roomToRepair" @close="roomToRepair = null" @saved="load" />
</template>

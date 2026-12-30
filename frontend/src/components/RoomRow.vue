<script setup>
// One room: its door sign on the left, its day on the right.
import { computed } from 'vue'
import { minutes, today } from '@/services/time'

const props = defineProps({ room: Object, bookings: Array, hours: Object, day: String })
defineEmits(['book', 'repair', 'repaired'])

// Where a time stands between opening (0) and closing (100).
function place(clock) {
  const opens = minutes(props.hours.opens)
  return ((minutes(clock) - opens) / (minutes(props.hours.closes) - opens)) * 100
}

const now = computed(() => {
  const at = place(new Date().toTimeString().slice(0, 5))
  return props.day === today() && at >= 0 && at <= 100 ? at : null
})

// Dark letters on a bright color, white letters on a dark one.
const ink = computed(() => {
  const [red, green, blue] = [1, 3, 5].map((i) => parseInt(props.room.color.slice(i, i + 2), 16))
  return red * 0.3 + green * 0.6 + blue * 0.1 > 150 ? '#1b1f3b' : '#ffffff'
})

const box = (booking) => ({
  left: `${place(booking.start)}%`,
  width: `${place(booking.end) - place(booking.start)}%`,
})
</script>

<template>
  <article class="room" :style="{ '--room': room.color, '--on-room': ink }">
    <div class="sign">
      <h3>{{ room.name }}</h3>
      <p>{{ room.seats }} seats{{ room.has_screen ? ', screen' : '' }}</p>
      <div class="actions">
        <button v-if="room.repair_note" @click="$emit('repaired')">Repaired</button>
        <template v-else>
          <button class="main" @click="$emit('book')">Book</button>
          <button @click="$emit('repair')">Needs repair</button>
        </template>
      </div>
    </div>
    <div class="lane" :class="{ closed: room.repair_note }">
      <p v-if="room.repair_note" class="note">Under repair: {{ room.repair_note }}</p>
      <div
        v-for="booking in bookings"
        :key="booking.id"
        class="booking"
        :style="box(booking)"
        :title="`${booking.title}, ${booking.booked_by}, ${booking.start} to ${booking.end}`"
      >
        <strong>{{ booking.title }}</strong>
        <span>{{ booking.booked_by }}</span>
      </div>
      <div v-if="now !== null" class="now" :style="{ left: `${now}%` }"></div>
    </div>
  </article>
</template>

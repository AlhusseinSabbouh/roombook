<script setup>
import { reactive, ref } from 'vue'
import BaseDialog from '@/components/BaseDialog.vue'
import { bookRoom } from '@/services/api'
import { longDay } from '@/services/time'

const props = defineProps({ room: Object, day: String })
const emit = defineEmits(['close', 'saved'])
const form = reactive({ title: '', start: '10:00', end: '11:00' })
const problem = ref('')

async function save() {
  problem.value = ''
  try {
    await bookRoom({ ...form, room: props.room.id, date: props.day })
    emit('saved')
    emit('close')
  } catch (error) {
    problem.value = error.message
  }
}
</script>

<template>
  <BaseDialog
    :title="`Book ${room.name}`"
    button="Book"
    :problem="problem"
    @close="emit('close')"
    @save="save"
  >
    <p>{{ longDay(day) }}</p>
    <label>
      Title
      <input v-model="form.title" maxlength="60" required autofocus />
    </label>
    <div class="two">
      <label>
        Start
        <input v-model="form.start" type="time" required />
      </label>
      <label>
        End
        <input v-model="form.end" type="time" required />
      </label>
    </div>
  </BaseDialog>
</template>

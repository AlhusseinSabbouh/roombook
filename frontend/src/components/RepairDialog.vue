<script setup>
import { ref } from 'vue'
import BaseDialog from '@/components/BaseDialog.vue'
import { startRepair } from '@/services/api'

const props = defineProps({ room: Object })
const emit = defineEmits(['close', 'saved'])
const note = ref('')
const problem = ref('')

async function save() {
  problem.value = ''
  try {
    await startRepair(props.room.id, note.value)
    emit('saved')
    emit('close')
  } catch (error) {
    problem.value = error.message
  }
}
</script>

<template>
  <BaseDialog
    :title="`${room.name} needs repair`"
    button="Close the room"
    :problem="problem"
    @close="emit('close')"
    @save="save"
  >
    <label>
      What is broken?
      <input v-model="note" maxlength="100" required autofocus />
    </label>
  </BaseDialog>
</template>

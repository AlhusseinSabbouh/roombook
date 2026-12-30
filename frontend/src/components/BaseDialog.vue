<script setup>
import { onMounted, ref } from 'vue'

defineProps({ title: String, button: String, problem: String })
const emit = defineEmits(['close', 'save'])
const dialog = ref(null)

onMounted(() => dialog.value.showModal())
</script>

<template>
  <dialog ref="dialog" @close="emit('close')">
    <form @submit.prevent="emit('save')">
      <h2>{{ title }}</h2>
      <slot />
      <p v-if="problem" class="problem" role="alert">{{ problem }}</p>
      <div class="buttons">
        <button type="button" @click="emit('close')">Cancel</button>
        <button class="main">{{ button }}</button>
      </div>
    </form>
  </dialog>
</template>

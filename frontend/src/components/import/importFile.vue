<script setup lang="ts">
import { ref } from 'vue'

const emit = defineEmits<{ (e: 'file-selected', file: File): void }>()

const isDragging = ref(false)
const fileInput = ref<HTMLInputElement | null>(null)

function openFilePicker() {
  fileInput.value?.click()
}

function onFileChange(event: Event) {
  const input = event.target as HTMLInputElement
  const file = input.files?.[0]
  if (file) emit('file-selected', file)
}

function onDrop(event: DragEvent) {
  isDragging.value = false
  const file = event.dataTransfer?.files?.[0]
  if (file) emit('file-selected', file)
}
</script>

<template>
  <div
    class="dropzone"
    :class="{ dragging: isDragging }"
    @dragover.prevent="isDragging = true"
    @dragleave.prevent="isDragging = false"
    @drop.prevent="onDrop"
  >
    <p>Déposer un fichier JSON ici</p>
    <p>ou</p>
    <button type="button" @click="openFilePicker">Choisir un fichier</button>
    <input
      ref="fileInput"
      type="file"
      accept=".json,application/json"
      hidden
      @change="onFileChange"
    />
  </div>
</template>

<style scoped>
.dropzone {
  border: 2px dashed var(--color-primary);
  border-radius: 8px;
  padding: 25px;
  text-align: center;
  font-size: 15px;
}

.dropzone p {
  margin: 8px 0;
}

.dropzone button {
  background: #fff;
  border: 1px solid var(--color-border);
  border-radius: 6px;
  padding: 10px 30px;
  cursor: pointer;
}

.dropzone button:hover {
  background: var(--color-bg);
}

.dragging {
  background: #eff6ff;
}
</style>

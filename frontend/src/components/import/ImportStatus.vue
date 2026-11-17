<script setup lang="ts">
// Les quatre états possibles d'un import
const states = [
  { key: 'pending', label: 'En attente' },
  { key: 'running', label: 'En cours' },
  { key: 'done', label: 'Terminé' },
  { key: 'error', label: 'Erreur' },
]
</script>

<template>
  <div class="status-row">
    <strong>État :</strong>
    <span v-for="state in states" :key="state.key" class="pill" :class="state.key">
      {{ state.label }}
    </span>
  </div>
</template>

<style scoped>
.status-row {
  display: flex;
  align-items: center;
  gap: 10px;
  margin-top: 16px;
  font-size: 14px;
}

.pill {
  color: #fff;
  font-size: 11px;
  font-weight: 700;
  padding: 7px 24px;
  border-radius: 999px;
}

.pending {
  background: var(--color-pending);
}
.running {
  background: var(--color-primary);
}
.done {
  background: var(--color-success);
}
.error {
  background: var(--color-error);
}
</style>

<script setup>
// defineModel crea un valor que se sincroniza con el componente padre (App.vue)
const busqueda = defineModel('busqueda', { type: String, default: '' })
const orden = defineModel('orden', { type: String, default: '' })
</script>

<template>
  <div class="barra">
    <input
      v-model="busqueda"
      type="search"
      placeholder="Buscar por nombre, género, descripción…"
      aria-label="Buscar juegos"
    />

    <select v-model="orden" aria-label="Ordenar juegos">
      <!-- Definimos las 3 opciones posibles -->
      <option value="">Más vendidos</option>
      <option value="asc">Año: más antiguos primero</option>
      <option value="desc">Año: más recientes primero</option>
    </select>
  </div>
</template>

<!-- Creamos el estilo de la barra de búsqueda-->

<style scoped>
.barra {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
}

input {
  flex: 1;
}

input,
select {
  background: #1a0b2e;
  color: white;
  border: 2px solid #6b21a8;
  border-radius: 12px;
  padding: 0.6rem 1rem;
}

input:focus,
select:focus {
  outline: none;
  border-color: #a855f7;
}

@media (max-width: 800px) {
  .barra {
    flex-direction: column;
  }
}
</style>

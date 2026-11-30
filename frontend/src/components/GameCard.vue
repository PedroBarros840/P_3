<!-- Tarjeta de un juego. Los datos llegan del backend a través de App.vue -->
<script setup>
import { ref, computed } from 'vue'

const props = defineProps({
  game: { type: Object, required: true },
  // Si hay sesión iniciada se ven los botones de editar y borrar
  logueado: { type: Boolean, default: false }
})

// Eventos con los que avisamos a App.vue de que queremos editar o borrar este juego
const emit = defineEmits(['editar', 'borrar'])

// Si la tarjeta está abierta (Ver más) o cerrada (Ver menos)
const abierta = ref(false)

// La fecha llega como texto 'AAAA-MM-DD', así que el año son los 4 primeros caracteres
const anio = computed(() => props.game.fecha.substring(0, 4))

// Fecha escrita en español, por ejemplo "18 de noviembre de 2011".
// Ponemos timeZone 'UTC' porque new Date('2011-11-18') cuenta la fecha en hora UTC,
// y sin esto en algunos países saldría el día anterior.
const fechaTexto = computed(() =>
  new Date(props.game.fecha).toLocaleDateString('es-ES', {
    day: 'numeric', month: 'long', year: 'numeric', timeZone: 'UTC'
  })
)

// Ventas en millones para que se lea mejor: 400000000 -> "+400M"
const ventasTexto = computed(() => '+' + Math.floor(props.game.ventas / 1000000) + 'M')
</script>

<template>
  <article class="card">
    <img :src="game.imagen" :alt="'Portada de ' + game.nombre" class="portada" />

    <div class="info">
      <header class="cabecera">
        <h2>{{ game.nombre }}</h2>
        <span class="nota">{{ game.valoracion }}</span>
      </header>

      <p class="meta">{{ anio }} · {{ game.plataformas.join(' · ') }}</p>

      <ul class="chips">
        <li v-for="etiqueta in game.etiquetas" :key="etiqueta">{{ etiqueta }}</li>
      </ul>

      <p class="descripcion">{{ game.descripcion }}</p>

      <div class="acciones">
        <!-- Un solo botón que cambia entre Ver más y Ver menos -->
        <button @click="abierta = !abierta">
          {{ abierta ? 'Ver menos' : 'Ver más' }}
        </button>
        <!-- El enlace es opcional, así que solo sale si el juego lo tiene -->
        <a v-if="game.url" :href="game.url" target="_blank" rel="noopener">Wikipedia</a>
        <!-- Botones que solo salen con sesión iniciada -->
        <button v-if="logueado" @click="emit('editar', game)">Editar</button>
        <button v-if="logueado" @click="emit('borrar', game)">Borrar</button>
      </div>

      <!-- Información que solo se ve con la tarjeta abierta -->
      <dl v-if="abierta" class="detalle">
        <dt>Lanzamiento</dt> <dd>{{ fechaTexto }}</dd>
        <dt>Creador</dt>     <dd>{{ game.creador }}</dd>
        <dt>Modos</dt>       <dd>{{ game.modos.join(', ') }}</dd>
        <dt>Ventas</dt>      <dd>{{ ventasTexto }} copias</dd>
        <dt>PEGI</dt>        <dd>{{ game.pegi }}</dd>
      </dl>
    </div>
  </article>
</template>

<!-- Estructura de la tarjeta y sus colores -->

<style scoped>
.card {
  display: flex;
  gap: 1rem;
  background: #6b21a8;
  border-radius: 16px;
  padding: 1rem;
  color: white;
}

.portada {
  width: 120px;
  height: 160px;
  flex-shrink: 0;              
  object-fit: contain;         
  background: #2e1065;
  border-radius: 10px;
}

.info {
  flex: 1;
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.cabecera {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  gap: 0.5rem;
}

h2 {
  margin: 0;
  font-size: 1.2rem;
}

.nota {
  background: #22c55e;
  color: black;
  font-weight: bold;
  border-radius: 8px;
  padding: 0.2rem 0.5rem;
}

.meta {
  margin: 0;
  font-size: 0.9rem;
  opacity: 0.75;
}

.chips {
  display: flex;
  flex-wrap: wrap;
  gap: 0.4rem;
  margin: 0;
  padding: 0;
  list-style: none;
}

.chips li {
  background: rgba(255, 255, 255, 0.15);
  border-radius: 999px;
  padding: 0.15rem 0.6rem;
  font-size: 0.8rem;
}

.descripcion {
  margin: 0;
  line-height: 1.4;
}

.acciones {
  display: flex;
  align-items: center;
  gap: 1rem;
}

button {
  background: none;
  border: 1px solid #e9d5ff;
  color: #e9d5ff;
  border-radius: 8px;
  padding: 0.3rem 0.8rem;
  cursor: pointer;
}

a {
  color: #e9d5ff;
}

.detalle {
  display: grid;
  grid-template-columns: auto 1fr;
  gap: 0.25rem 1rem;
  margin: 0;
}

.detalle dt {
  opacity: 0.75;
}

.detalle dd {
  margin: 0;
}
</style>

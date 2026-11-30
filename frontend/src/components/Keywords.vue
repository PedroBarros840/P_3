<!-- Nube de palabras clave sacadas de las descripciones de los juegos que se están viendo -->
<script setup>
import { computed } from 'vue'

const props = defineProps({
  juegos: { type: Array, required: true }
})

// Evento con el que avisamos a App.vue de la palabra pulsada
const emit = defineEmits(['buscar'])

// Palabras que no aportan nada (artículos, preposiciones...) y que no queremos en la nube
const PALABRAS_VACIAS = new Set([
  'de', 'del', 'la', 'las', 'el', 'los', 'lo', 'un', 'una', 'y', 'e', 'o', 'u',
  'a', 'al', 'en', 'con', 'por', 'para', 'sin', 'sobre', 'contra', 'hasta', 'frente',
  'que', 'se', 'su', 'sus', 'como', 'donde', 'mientras', 'cada', 'todo', 'solo', 'junto'
])

// Lista de palabras clave con cuántos juegos las usan: [{ palabra: 'mundo', veces: 4 }, ...]
const keywords = computed(() => {
  // contador guarda para cada palabra en cuántos juegos aparece: 'mundo' -> 4
  const contador = new Map()

  for (const juego of props.juegos) {
    // Separa la descripción en palabras: "Mundo abierto, bloques." -> ['mundo', 'abierto', 'bloques']
    // match devuelve null si no encuentra ninguna, y en ese caso usamos una lista vacía
    const palabras = juego.descripcion.toLowerCase().match(/[a-záéíóúüñ0-9]+/g) || []

    // El Set quita las palabras repetidas, para contar cada palabra una sola vez por juego
    for (const palabra of new Set(palabras)) {
      if (palabra.length < 3) continue                // muy cortas
      if (PALABRAS_VACIAS.has(palabra)) continue      // sin significado
      if (/^\d+$/.test(palabra)) continue              // solo números (1899)
      contador.set(palabra, (contador.get(palabra) || 0) + 1)
    }
  }

  // Pasamos el contador a una lista de objetos y la ordenamos:
  // primero las que salen en más juegos y, si empatan, por orden alfabético
  const lista = []
  for (const [palabra, veces] of contador) {
    lista.push({ palabra: palabra, veces: veces })
  }
  return lista.sort((a, b) => b.veces - a.veces || a.palabra.localeCompare(b.palabra))
})

// La palabra más repetida, para calcular los tamaños
const maxVeces = computed(() => Math.max(1, ...keywords.value.map(k => k.veces)))

// De 0.8rem (aparece poco) a 1.7rem (la que más aparece)
function tamano(veces) {
  return 0.8 + (veces / maxVeces.value) * 0.9 + 'rem'
}
</script>

<template>
  <footer class="pie">
    <h2>Palabras clave</h2>

    <ul v-if="keywords.length > 0" class="nube">
      <li v-for="k in keywords" :key="k.palabra">
        <button
          :style="{ fontSize: tamano(k.veces) }"
          :title="'Aparece en ' + k.veces + ' juego(s)'"
          @click="emit('buscar', k.palabra)"
        >
          {{ k.palabra }}
        </button>
      </li>
    </ul>

    <p v-else>No hay palabras clave para mostrar.</p>

    <p class="fuente">
      Datos: Wikipedia · Valoraciones: Metacritic (Super Mario Bros.: IMDb)
    </p>
  </footer>
</template>

<!-- Creamos el estilo de las keywords-->

<style scoped>
.pie {
  margin-top: 4rem;
  padding-top: 2rem;
  border-top: 2px solid #6b21a8;
  color: #c4b5fd;
  text-align: center;
}

h2 {
  color: white;
}

.nube {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  align-items: center;
  gap: 0.4rem 0.9rem;
  margin: 0;
  padding: 0;
  list-style: none;
}

.nube button {
  background: none;
  border: none;
  padding: 0;
  color: #d8b4fe;
  cursor: pointer;
}

.nube button:hover {
  color: white;
  text-decoration: underline;
}

.fuente {
  margin-top: 2rem;
  font-size: 0.8rem;
  opacity: 0.6;
}
</style>

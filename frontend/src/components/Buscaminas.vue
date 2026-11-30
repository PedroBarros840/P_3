<!-- Buscaminas de 9x9 con 10 minas -->
<script setup>
import { ref, computed } from 'vue'

const FILAS = 9
const COLUMNAS = 9
const MINAS = 10

// El tablero es una lista de 81 casillas. La casilla de la fila f y la columna c está en la posición f * 9 + c
const tablero = ref([])

// Estado de la partida: 'esperando' (aún no se ha pulsado nada), 'jugando', 'ganado' o 'perdido'
const estado = ref('esperando')

// Minas que quedan por marcar: las minas menos las banderas puestas
const minasRestantes = computed(() => MINAS - tablero.value.filter(c => c.bandera).length)

// Devuelve las posiciones de las casillas de alrededor (hasta 8, menos en los bordes)
function vecinos(i) {
  const f = Math.floor(i / COLUMNAS)
  const c = i % COLUMNAS
  const lista = []
  for (let df = -1; df <= 1; df++) {
    for (let dc = -1; dc <= 1; dc++) {
      const nf = f + df
      const nc = c + dc
      if (df === 0 && dc === 0) continue
      if (nf >= 0 && nf < FILAS && nc >= 0 && nc < COLUMNAS) lista.push(nf * COLUMNAS + nc)
    }
  }
  return lista
}

// Crea un tablero vacío; las minas se colocan en el primer clic
function nuevaPartida() {
  const celdas = []
  for (let i = 0; i < FILAS * COLUMNAS; i++) {
    celdas.push({ mina: false, abierta: false, bandera: false, vecinas: 0 })
  }
  tablero.value = celdas
  estado.value = 'esperando'
}

// Reparte las minas al azar evitando la casilla del primer clic (así nunca se pierde a la primera)
function colocarMinas(primera) {
  let colocadas = 0
  while (colocadas < MINAS) {
    const i = Math.floor(Math.random() * tablero.value.length)
    if (i !== primera && !tablero.value[i].mina) {
      tablero.value[i].mina = true
      colocadas++
    }
  }

  // Para cada casilla contamos cuántas minas tiene alrededor (es el número que se ve al destaparla)
  tablero.value.forEach((celda, i) => {
    celda.vecinas = vecinos(i).filter(v => tablero.value[v].mina).length
  })
}

// Destapa la casilla; si no tiene minas alrededor destapa también las vecinas
function destapar(i) {
  const celda = tablero.value[i]
  if (celda.abierta || celda.bandera) return
  celda.abierta = true
  if (celda.vecinas === 0) vecinos(i).forEach(destapar)
}

// Clic izquierdo en una casilla
function pulsar(i) {
  const celda = tablero.value[i]
  if (estado.value === 'ganado' || estado.value === 'perdido') return
  if (celda.abierta || celda.bandera) return

  if (estado.value === 'esperando') {
    colocarMinas(i)
    estado.value = 'jugando'
  }

  if (celda.mina) {
    // Al perder se enseñan todas las minas
    tablero.value.forEach(c => { if (c.mina) c.abierta = true })
    estado.value = 'perdido'
    return
  }

  destapar(i)

  // Se gana cuando todas las casillas sin mina están abiertas
  if (tablero.value.every(c => c.mina || c.abierta)) estado.value = 'ganado'
}

// Clic derecho (o Alt + clic): pone o quita la bandera
function ponerBandera(i) {
  const celda = tablero.value[i]
  if (estado.value === 'ganado' || estado.value === 'perdido' || celda.abierta) return
  celda.bandera = !celda.bandera
}

// Texto que se pinta dentro de cada casilla
function contenido(celda) {
  if (!celda.abierta) return celda.bandera ? '🚩' : ''
  if (celda.mina) return '💣'
  return celda.vecinas > 0 ? celda.vecinas : ''
}

// Al cargar el componente empezamos con un tablero nuevo
nuevaPartida()
</script>

<template>
  <section class="buscaminas">
    <h2>Buscaminas</h2>

    <p>Minas restantes: {{ minasRestantes }}</p>

    <p v-if="estado === 'ganado'">¡Has ganado!</p>
    <p v-else-if="estado === 'perdido'">¡Boom! Has perdido.</p>
    <p v-else>Clic izquierdo: destapar · Alt + clic o clic derecho: bandera</p>

    <div class="tablero">
      <button
        v-for="(celda, i) in tablero"
        :key="i"
        class="celda"
        :class="{ abierta: celda.abierta }"
        @click.exact="pulsar(i)"
        @click.alt="ponerBandera(i)" 
        @contextmenu.prevent="ponerBandera(i)"
      >
        {{ contenido(celda) }}
      </button>
    </div>

    <p><button @click="nuevaPartida">Reiniciar</button></p>
  </section>
</template>

<style scoped>
.buscaminas {
  margin-top: 4rem;
  text-align: center;
  color: #c4b5fd;
}

h2 {
  color: white;
}

.tablero {
  display: inline-grid;
  grid-template-columns: repeat(9, 2rem);
  gap: 2px;
}

.celda {
  width: 2rem;
  height: 2rem;
  padding: 0;
  background: #6b21a8;
  color: white;
  border: 1px solid #a855f7;
}

.celda.abierta {
  background: #1a0b2e;
}
</style>

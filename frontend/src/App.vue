<!-- Componente principal. Es la web de la P1B, pero ahora los juegos vienen del backend de Flask -->
<script setup>
import { ref, computed, onMounted } from 'vue'
import api from './plugins/axios'
import GameCard from './components/GameCard.vue'
import SearchBar from './components/SearchBar.vue'
import Keywords from './components/Keywords.vue'
import Buscaminas from './components/Buscaminas.vue'
import LoginForm from './components/LoginForm.vue'
import GameForm from './components/GameForm.vue'

// ---------- Juegos del backend ----------

// Lista de juegos. Antes salía de games.js y ahora la pedimos al backend
const games = ref([])

// Mensaje de error si falla alguna petición
const error = ref('')

// Función que pide los juegos al backend (GET /api/juegos)
async function cargarJuegos() {
  try {
    const respuesta = await api.get('/juegos')
    games.value = respuesta.data
    error.value = ''
  } catch (e) {
    error.value = 'No se pudieron cargar los juegos. ¿Está arrancado el backend?'
  }
}

// Cargamos los juegos nada más abrir la web
onMounted(cargarJuegos)

// ---------- Sesión ----------

// Token que nos da el backend al hacer login. Si está vacío es que no hay sesión iniciada
const token = ref('')

// Función que se ejecuta cuando LoginForm avisa de que el login ha ido bien
function iniciarSesion(nuevoToken) {
  token.value = nuevoToken
  error.value = ''
}

// Al cerrar sesión olvidamos el token y cerramos el formulario si estaba abierto
function cerrarSesion() {
  token.value = ''
  formularioAbierto.value = false
}

// Cabecera con el token, para las peticiones que lo necesitan (añadir, editar y borrar)
function cabeceras() {
  return { headers: { Authorization: 'Bearer ' + token.value } }
}

// Función que enseña el error de una petición que ha fallado.
// Si el backend contesta 401 es que el token ya no vale. Pasa, por ejemplo, si se hace login
// desde otro sitio, porque cada login crea un token nuevo y el anterior deja de servir.
// En ese caso cerramos la sesión para que se vuelva a entrar.
function mostrarError(e, mensaje) {
  if (e.response && e.response.status === 401) {
    token.value = ''
    error.value = 'La sesión ha caducado, vuelve a iniciar sesión'
  } else {
    error.value = mensaje
  }
}

// ---------- Añadir, editar y borrar ----------

// Si el formulario se ve y qué juego se está editando (null = juego nuevo)
const formularioAbierto = ref(false)
const juegoEditando = ref(null)

// Función para abrir el formulario vacío
function nuevoJuego() {
  juegoEditando.value = null
  formularioAbierto.value = true
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Función para abrir el formulario con los datos de un juego
function editarJuego(juego) {
  juegoEditando.value = juego
  formularioAbierto.value = true
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Vale true mientras se está guardando un juego.
// Sirve para que, si se hace doble clic en Guardar, el juego no se mande (y se cree) dos veces.
const guardando = ref(false)

// Función que guarda el juego que llega del formulario.
// Si estamos editando hace PUT /api/juegos/<id> y si es nuevo hace POST /api/juegos
async function guardarJuego(datos) {
  if (guardando.value) return
  guardando.value = true
  try {
    if (juegoEditando.value) {
      await api.put('/juegos/' + juegoEditando.value.id, datos, cabeceras())
    } else {
      await api.post('/juegos', datos, cabeceras())
    }
    formularioAbierto.value = false
    // Volvemos a pedir los juegos para ver el cambio tal y como ha quedado en la base de datos
    cargarJuegos()
  } catch (e) {
    mostrarError(e, 'No se pudo guardar el juego')
  }
  guardando.value = false
}

// Función que borra un juego (DELETE /api/juegos/<id>) después de preguntar
async function borrarJuego(juego) {
  if (!confirm('¿Borrar ' + juego.nombre + '?')) return
  try {
    await api.delete('/juegos/' + juego.id, cabeceras())
    cargarJuegos()
  } catch (e) {
    mostrarError(e, 'No se pudo borrar el juego')
  }
}

// ---------- Buscador y orden (igual que en la P1B) ----------

// Lo que el usuario ha escrito en el buscador y el orden elegido
const busqueda = ref('')
const orden = ref('')

// Pasa a minúsculas y quita tildes: "Acción" -> "accion"
function normalizar(texto) {
  return texto.toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '')
}

// Lista que se enseña en pantalla: los juegos filtrados por la búsqueda y ordenados
const juegosMostrados = computed(() => {
  // Separamos la búsqueda en palabras: "mundo abierto" -> ['mundo', 'abierto']
  const palabras = normalizar(busqueda.value).split(/\s+/).filter(p => p !== '')

  // Un juego se enseña si su texto contiene TODAS las palabras buscadas
  const filtrados = games.value.filter(game => {
    const texto = normalizar(
      [game.nombre, game.descripcion, game.creador, ...game.etiquetas].join(' ')
    )
    return palabras.every(palabra => texto.includes(palabra))
  })

  // Ordenamos por fecha si se ha elegido. Si no, se quedan como vienen del backend (por ventas).
  // filter ya ha creado una lista nueva, así que ordenarla no cambia games.
  if (orden.value === 'asc') {
    filtrados.sort((a, b) => a.fecha.localeCompare(b.fecha))
  } else if (orden.value === 'desc') {
    filtrados.sort((a, b) => b.fecha.localeCompare(a.fecha))
  }

  return filtrados
})

// Al pulsar una palabra clave la escribimos en el buscador y subimos arriba
function buscarPalabra(palabra) {
  busqueda.value = palabra
  window.scrollTo({ top: 0, behavior: 'smooth' })
}
</script>

<template>
  <main>
    <h1>Los juegos más vendidos de la historia</h1>

    <!-- Sin sesión se ve el login. Con sesión, los botones de añadir y de salir -->
    <LoginForm v-if="!token" @login="iniciarSesion" />
    <div v-else class="sesion">
      <button @click="nuevoJuego">Añadir juego</button>
      <button @click="cerrarSesion">Cerrar sesión</button>
    </div>

    <!-- El key hace que el formulario se cree de nuevo cada vez que cambia el juego que se edita,
         así sus campos se rellenan con los datos del juego nuevo -->
    <GameForm
      v-if="formularioAbierto"
      :key="juegoEditando ? juegoEditando.id : 'nuevo'"
      :juego="juegoEditando"
      @guardar="guardarJuego"
      @cancelar="formularioAbierto = false"
    />

    <p v-if="error" class="error">{{ error }}</p>

    <SearchBar v-model:busqueda="busqueda" v-model:orden="orden" />

    <p class="contador">Mostrando {{ juegosMostrados.length }} de {{ games.length }} juegos</p>

    <section v-if="juegosMostrados.length > 0" class="grid">
      <GameCard
        v-for="game in juegosMostrados"
        :key="game.id"
        :game="game"
        :logueado="token !== ''"
        @editar="editarJuego"
        @borrar="borrarJuego"
      />
    </section>

    <p v-else class="vacio">No hay ningún juego que coincida con "{{ busqueda }}".</p>

    <Buscaminas />

    <Keywords :juegos="juegosMostrados" @buscar="buscarPalabra" />
  </main>
</template>

<style scoped>
main {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem 1rem;
}

h1 {
  color: white;
  text-align: center;
  font-size: 80px;
}

.grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1.5rem;
  align-items: start;
}

.contador,
.vacio {
  color: #c4b5fd;
}

.sesion {
  display: flex;
  gap: 0.6rem;
  margin-bottom: 1.5rem;
}

.vacio {
  text-align: center;
  padding: 3rem 0;
}

/* En pantallas estrechas, una tarjeta por fila */
@media (max-width: 800px) {
  .grid {
    grid-template-columns: 1fr;
  }
}
</style>

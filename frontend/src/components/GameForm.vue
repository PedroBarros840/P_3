<!-- Formulario para añadir o editar un juego. Es el mismo para las dos cosas -->
<script setup>
import { ref } from 'vue'

// Si App.vue nos pasa un juego, lo estamos editando. Si no (null), es un juego nuevo
const props = defineProps({
  juego: { type: Object, default: null }
})

// Eventos con los que avisamos a App.vue
const emit = defineEmits(['guardar', 'cancelar'])

// Juego vacío para cuando añadimos uno nuevo
const vacio = {
  nombre: '', imagen: '', url: '', valoracion: '', etiquetas: [], plataformas: [],
  fecha: '', creador: '', descripcion: '', modos: [], ventas: '', pegi: ''
}
const juego = props.juego || vacio

// Datos del formulario, rellenos con los del juego (o vacíos si es nuevo).
// Las listas se escriben como texto separado por comas: ['PC', 'Xbox'] -> "PC, Xbox"
const nombre = ref(juego.nombre)
const imagen = ref(juego.imagen)
const url = ref(juego.url)
const valoracion = ref(juego.valoracion)
const etiquetas = ref(juego.etiquetas.join(', '))
const plataformas = ref(juego.plataformas.join(', '))
const fecha = ref(juego.fecha)
const creador = ref(juego.creador)
const descripcion = ref(juego.descripcion)
const modos = ref(juego.modos.join(', '))
const ventas = ref(juego.ventas)
const pegi = ref(juego.pegi)

// Función que pasa el texto a lista: "PC, Xbox" -> ['PC', 'Xbox']
// trim quita los espacios de los lados y el filter quita los huecos vacíos (por ejemplo "PC,,Xbox")
function aLista(texto) {
  return texto.split(',').map(t => t.trim()).filter(t => t !== '')
}

// Función que manda los datos del juego a App.vue, que es quien habla con el backend
function guardar() {
  emit('guardar', {
    nombre: nombre.value,
    imagen: imagen.value,
    url: url.value,
    valoracion: valoracion.value,
    etiquetas: aLista(etiquetas.value),
    plataformas: aLista(plataformas.value),
    fecha: fecha.value,
    creador: creador.value,
    descripcion: descripcion.value,
    modos: aLista(modos.value),
    ventas: ventas.value,
    pegi: pegi.value
  })
}
</script>

<template>
  <!-- Los required, min, max y maxlength los comprueba el navegador antes de enviar el formulario -->
  <form class="formulario" @submit.prevent="guardar">
    <h2>{{ props.juego ? 'Editar juego' : 'Añadir juego' }}</h2>

    <label>
      Nombre
      <input v-model="nombre" type="text" maxlength="100" required />
    </label>

    <label>
      Imagen (ruta de la carpeta public o enlace a una imagen)
      <input v-model="imagen" type="text" maxlength="200" placeholder="/img/minecraft.png" />
    </label>

    <label>
      Enlace a Wikipedia
      <input v-model="url" type="url" maxlength="200" placeholder="https://en.wikipedia.org/wiki/..." />
    </label>

    <label>
      Valoración (0 a 100)
      <input v-model.number="valoracion" type="number" min="0" max="100" step="1" required />
    </label>

    <label>
      Etiquetas (separadas por comas)
      <input v-model="etiquetas" type="text" placeholder="Acción, Aventura" required />
    </label>

    <label>
      Plataformas (separadas por comas)
      <input v-model="plataformas" type="text" placeholder="PC, PlayStation, Xbox" required />
    </label>

    <label>
      Fecha de lanzamiento
      <input v-model="fecha" type="date" required />
    </label>

    <label>
      Creador
      <input v-model="creador" type="text" maxlength="100" required />
    </label>

    <label>
      Descripción
      <textarea v-model="descripcion" required></textarea>
    </label>

    <label>
      Modos de juego (separados por comas)
      <input v-model="modos" type="text" placeholder="Un jugador, Multijugador" required />
    </label>

    <label>
      Ventas (copias vendidas)
      <input v-model.number="ventas" type="number" min="0" step="1" required />
    </label>

    <label>
      PEGI
      <input v-model.number="pegi" type="number" min="3" max="18" step="1" required />
    </label>

    <div class="botones">
      <button type="submit">Guardar</button>
      <button type="button" @click="emit('cancelar')">Cancelar</button>
    </div>
  </form>
</template>

<style scoped>
.formulario {
  display: flex;
  flex-direction: column;
  gap: 0.8rem;
  background: #1a0b2e;
  border: 2px solid #6b21a8;
  border-radius: 16px;
  padding: 1.2rem;
  margin-bottom: 2rem;
}

h2 {
  color: white;
  margin: 0;
}

/* Cada etiqueta lleva el texto encima y el campo debajo */
label {
  display: flex;
  flex-direction: column;
  gap: 0.3rem;
  color: #c4b5fd;
}

textarea {
  min-height: 80px;
}

.botones {
  display: flex;
  gap: 0.6rem;
}
</style>

<!-- Formulario de login. Si el usuario y la contraseña son buenos, el backend nos da un token -->
<script setup>
import { ref } from 'vue'
import api from '@/plugins/axios'

// Evento con el que pasamos el token a App.vue
const emit = defineEmits(['login'])

// Datos del formulario
const usuario = ref('')
const password = ref('')

// Mensaje de error si el login falla
const error = ref('')

// Función que manda el usuario y la contraseña al backend (POST /api/login)
async function entrar() {
  try {
    const respuesta = await api.post('/login', {
      usuario: usuario.value,
      password: password.value
    })
    error.value = ''
    emit('login', respuesta.data.token)
  } catch (e) {
    // El backend contesta 401 si el usuario no existe o la contraseña no es la buena
    error.value = 'Usuario o contraseña incorrectos'
  }
}
</script>

<template>
  <form class="login" @submit.prevent="entrar">
    <input v-model="usuario" type="text" placeholder="Usuario" required />
    <input v-model="password" type="password" placeholder="Contraseña" required />
    <button type="submit">Entrar</button>
    <span v-if="error" class="error">{{ error }}</span>
  </form>
</template>

<style scoped>
.login {
  display: flex;
  align-items: center;
  gap: 0.6rem;
  margin-bottom: 1.5rem;
}
</style>

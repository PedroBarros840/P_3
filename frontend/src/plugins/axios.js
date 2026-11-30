// Instancia de axios para hablar con nuestro backend de Flask (igual que en el ejercicio 1).
// Así la dirección del backend solo se escribe aquí, y en los componentes basta con poner api.get('/juegos').
import axios from 'axios'

const api = axios.create({
  // En la nube el backend está en otro dominio (Render). Su dirección se pone al compilar con la
  // variable VITE_API_URL (p. ej. https://juegos-backend.onrender.com/api).
  // Si no está, usamos '/api' como en la P2B (nginx reenvía /api al backend).
  baseURL: import.meta.env.VITE_API_URL || '/api',
  // El plan gratis de Render "duerme" el backend si nadie lo usa en 15 minutos y tarda
  // hasta un minuto en despertar, así que damos 90 segundos en vez de 10.
  timeout: 90000
})

export default api

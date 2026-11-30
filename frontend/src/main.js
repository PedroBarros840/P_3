// main.js es el punto de entrada de la aplicación (viene así al crear el proyecto de Vue)
import { createApp } from 'vue'
import App from './App.vue'

// Estilo general de la página
import './style.css'

// Creamos la aplicación con el componente App y la metemos en el <div id="app"> de index.html
createApp(App).mount('#app')

<script setup>
import { ref, computed, onMounted, onUnmounted } from 'vue'
import axios from 'axios'
import { Chart } from 'chart.js/auto'
import { API_URL } from '../config'

const API_BASE = API_URL

const isLoading = ref(false)
const errorMessage = ref('')
const lastUpdated = ref(null)

const stats = ref({
  autores: 0,
  libros: 0,
  estudiantes: 0,
  prestamos: 0,
  usuarios: 0
})

const booksChartEl = ref(null)
const loansChartEl = ref(null)

let booksChart = null
let loansChart = null

const statusLabel = computed(() => {
  if (isLoading.value) return 'Actualizando datos...'
  if (errorMessage.value) return 'Sin conexion con el backend'
  return lastUpdated.value ? 'Actualizado' : 'Listo para cargar'
})

const statusClass = computed(() => {
  if (isLoading.value) return 'status warning'
  if (errorMessage.value) return 'status danger'
  return 'status success'
})

const statCards = computed(() => [
  { label: 'Autores', value: stats.value.autores, icon: '✍️' },
  { label: 'Libros', value: stats.value.libros, icon: '📘' },
  { label: 'Estudiantes', value: stats.value.estudiantes, icon: '🎓' },
  { label: 'Prestamos', value: stats.value.prestamos, icon: '📄' },
  { label: 'Usuarios', value: stats.value.usuarios, icon: '👥' }
])

const groupBy = (rows, key) => {
  return rows.reduce((acc, row) => {
    const rawValue = row?.[key]
    const normalized = rawValue ? String(rawValue).trim() : 'Sin dato'
    acc[normalized] = (acc[normalized] || 0) + 1
    return acc
  }, {})
}

const destroyCharts = () => {
  if (booksChart) {
    booksChart.destroy()
    booksChart = null
  }
  if (loansChart) {
    loansChart.destroy()
    loansChart = null
  }
}

const buildCharts = (libros, prestamos) => {
  destroyCharts()

  const generoCounts = groupBy(libros, 'genero')
  const generoLabels = Object.keys(generoCounts)
  const generoValues = Object.values(generoCounts)

  if (booksChartEl.value) {
    booksChart = new Chart(booksChartEl.value, {
      type: 'bar',
      data: {
        labels: generoLabels.length ? generoLabels : ['Sin datos'],
        datasets: [
          {
            label: 'Libros por genero',
            data: generoValues.length ? generoValues : [0],
            backgroundColor: '#ff7a18',
            borderRadius: 10
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { display: false }
        },
        scales: {
          x: {
            ticks: { color: '#2c3e50' },
            grid: { display: false }
          },
          y: {
            ticks: { color: '#2c3e50' },
            grid: { color: 'rgba(44, 62, 80, 0.1)' }
          }
        }
      }
    })
  }

  const estadoCounts = groupBy(prestamos, 'estado')
  const estadoLabels = Object.keys(estadoCounts)
  const estadoValues = Object.values(estadoCounts)

  if (loansChartEl.value) {
    loansChart = new Chart(loansChartEl.value, {
      type: 'doughnut',
      data: {
        labels: estadoLabels.length ? estadoLabels : ['Sin datos'],
        datasets: [
          {
            data: estadoValues.length ? estadoValues : [0],
            backgroundColor: ['#2ec4b6', '#ff9f1c', '#3a86ff', '#ff595e'],
            borderWidth: 0
          }
        ]
      },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: {
            position: 'bottom',
            labels: { color: '#2c3e50' }
          }
        }
      }
    })
  }
}

const fetchData = async () => {
  isLoading.value = true
  errorMessage.value = ''

  try {
    const [autores, libros, estudiantes, prestamos, usuarios] = await Promise.all([
      axios.get(`${API_BASE}/autores`),
      axios.get(`${API_BASE}/libros`),
      axios.get(`${API_BASE}/estudiantes`),
      axios.get(`${API_BASE}/prestamos`),
      axios.get(`${API_BASE}/usuarios`)
    ])

    stats.value = {
      autores: autores.data.length,
      libros: libros.data.length,
      estudiantes: estudiantes.data.length,
      prestamos: prestamos.data.length,
      usuarios: usuarios.data.length
    }

    buildCharts(libros.data, prestamos.data)
    lastUpdated.value = new Date()
  } catch (error) {
    errorMessage.value = error?.message || 'No se pudo cargar el dashboard'
  } finally {
    isLoading.value = false
  }
}

onMounted(() => {
  Chart.defaults.font.family = 'Space Grotesk, system-ui, sans-serif'
  fetchData()
})

onUnmounted(() => {
  destroyCharts()
})
</script>

<template>
  <section class="dashboard">
    <div class="hero">
      <div class="hero-text">
        <p class="eyebrow">Panel de control</p>
        <h1>Dashboard Biblioteca</h1>
        <p class="subtitle">
          Resumen dinamico de la actividad de tu biblioteca. Usa el boton para
          refrescar datos en tiempo real.
        </p>
        <div class="hero-actions">
          <button class="btn-refresh" :disabled="isLoading" @click="fetchData">
            {{ isLoading ? 'Actualizando...' : 'Actualizar datos' }}
          </button>
          <span :class="statusClass">{{ statusLabel }}</span>
        </div>
        <p v-if="lastUpdated" class="timestamp">
          Ultima actualizacion: {{ lastUpdated.toLocaleString() }}
        </p>
      </div>
      <div class="hero-panel">
        <div class="hero-panel-card">
          <p class="panel-label">Total de registros</p>
          <h2>{{
            stats.autores + stats.libros + stats.estudiantes + stats.prestamos + stats.usuarios
          }}</h2>
          <p class="panel-sub">Sumatoria de todas las tablas conectadas.</p>
        </div>
      </div>
    </div>

    <div class="stat-grid">
      <article v-for="card in statCards" :key="card.label" class="stat-card">
        <span class="stat-icon">{{ card.icon }}</span>
        <div>
          <p class="stat-label">{{ card.label }}</p>
          <h3 class="stat-value">{{ card.value }}</h3>
        </div>
      </article>
    </div>

    <div v-if="errorMessage" class="error-banner">
      {{ errorMessage }}
    </div>

    <div class="charts-grid">
      <div class="chart-card">
        <div class="chart-header">
          <h3>Libros por genero</h3>
          <span class="chip">Distribucion</span>
        </div>
        <div class="chart-body">
          <canvas ref="booksChartEl"></canvas>
        </div>
      </div>
      <div class="chart-card">
        <div class="chart-header">
          <h3>Prestamos por estado</h3>
          <span class="chip">Estado actual</span>
        </div>
        <div class="chart-body">
          <canvas ref="loansChartEl"></canvas>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
.dashboard {
  padding: 30px 24px 60px;
  display: flex;
  flex-direction: column;
  gap: 28px;
  position: relative;
}

.dashboard::before {
  content: '';
  position: absolute;
  top: 0;
  right: 0;
  width: 48vw;
  height: 40vh;
  background: radial-gradient(circle at top right, rgba(52, 116, 196, 0.28), transparent 65%);
  pointer-events: none;
}

.hero {
  display: grid;
  gap: 24px;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  align-items: center;
}

.hero-text h1 {
  font-family: 'Fraunces', serif;
  font-size: clamp(2rem, 3.5vw, 3rem);
  margin: 0.4rem 0;
  color: #0b1f3a;
}

.eyebrow {
  text-transform: uppercase;
  letter-spacing: 0.2em;
  font-size: 0.7rem;
  color: #1c5aa6;
  font-weight: 700;
}

.subtitle {
  margin: 0 0 18px;
  max-width: 520px;
  color: #4a5f7a;
}

.hero-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
}

.btn-refresh {
  background: #1c5aa6;
  color: #fff;
  border: none;
  padding: 12px 20px;
  border-radius: 999px;
  font-weight: 600;
  cursor: pointer;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.btn-refresh:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-refresh:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 12px 24px rgba(28, 90, 166, 0.25);
}

.status {
  padding: 6px 12px;
  border-radius: 999px;
  font-size: 0.85rem;
  font-weight: 600;
}

.status.success {
  background: rgba(61, 132, 221, 0.18);
  color: #1d4f8d;
}

.status.warning {
  background: rgba(77, 163, 255, 0.2);
  color: #1c5aa6;
}

.status.danger {
  background: rgba(255, 102, 133, 0.2);
  color: #a22945;
}

.timestamp {
  margin-top: 12px;
  color: #6b7a76;
  font-size: 0.85rem;
}

.hero-panel {
  display: flex;
  justify-content: flex-end;
}

.hero-panel-card {
  background: #0b1f3a;
  color: #fff;
  padding: 28px;
  border-radius: 24px;
  box-shadow: 0 20px 40px rgba(11, 31, 58, 0.3);
  animation: floatIn 0.6s ease both;
}

.panel-label {
  margin: 0;
  font-size: 0.85rem;
  text-transform: uppercase;
  letter-spacing: 0.15em;
  opacity: 0.7;
}

.panel-sub {
  margin: 10px 0 0;
  color: rgba(255, 255, 255, 0.7);
}

.stat-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(160px, 1fr));
  gap: 16px;
}

.stat-card {
  background: #fff;
  border-radius: 20px;
  padding: 18px;
  display: flex;
  align-items: center;
  gap: 12px;
  box-shadow: 0 10px 24px rgba(11, 31, 58, 0.08);
  animation: fadeUp 0.6s ease both;
}

.stat-icon {
  font-size: 1.6rem;
}

.stat-label {
  margin: 0;
  font-size: 0.85rem;
  color: #5a6f89;
  text-transform: uppercase;
  letter-spacing: 0.08em;
}

.stat-value {
  margin: 4px 0 0;
  font-size: 1.6rem;
  color: #0b1f3a;
}

.error-banner {
  background: rgba(255, 102, 133, 0.12);
  color: #a22945;
  padding: 14px 18px;
  border-radius: 14px;
  font-weight: 600;
}

.charts-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 18px;
}

.chart-card {
  background: #fff;
  border-radius: 24px;
  padding: 20px;
  box-shadow: 0 16px 32px rgba(11, 31, 58, 0.1);
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.chart-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
}

.chart-body {
  position: relative;
  height: 260px;
}

.chip {
  background: rgba(11, 31, 58, 0.08);
  color: #0b1f3a;
  padding: 4px 10px;
  border-radius: 999px;
  font-size: 0.75rem;
  font-weight: 600;
}

@keyframes fadeUp {
  from {
    opacity: 0;
    transform: translateY(12px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@keyframes floatIn {
  from {
    opacity: 0;
    transform: translateY(18px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

@media (max-width: 768px) {
  .dashboard {
    padding: 24px 16px 40px;
  }

  .hero-panel {
    justify-content: flex-start;
  }
}
</style>

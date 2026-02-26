<template>
  <div class="dashboard-container">
    <header class="dashboard-header">
      <h1>Panel de Moderación</h1>
      <p class="welcome-text">Bienvenido, <strong>{{ usuario?.usuario || 'Moderador' }}</strong>. Aquí tienes un resumen de la biblioteca.</p>
    </header>

    <div v-if="loading" class="loading-state">
      <div class="spinner"></div>
      <p>Cargando estadísticas...</p>
    </div>
    
    <div v-else class="content-wrapper">
      <!-- Tarjetas de Estadísticas -->
      <div class="stats-grid">
        <div class="stat-card blue" @click="$router.push('/libros')">
          <div class="icon">📚</div>
          <div class="info">
            <h3>Libros</h3>
            <p class="number">{{ stats.libros }}</p>
            <p class="label">En catálogo</p>
          </div>
        </div>
        
        <div class="stat-card green" @click="$router.push('/estudiantes')">
          <div class="icon">🎓</div>
          <div class="info">
            <h3>Estudiantes</h3>
            <p class="number">{{ stats.estudiantes }}</p>
            <p class="label">Registrados</p>
          </div>
        </div>
        
        <div class="stat-card orange" @click="$router.push('/prestamos')">
          <div class="icon">📖</div>
          <div class="info">
            <h3>Préstamos Activos</h3>
            <p class="number">{{ stats.prestamosActivos }}</p>
            <p class="label">Pendientes de devolución</p>
          </div>
        </div>
      </div>

      <!-- Acciones Rápidas -->
      <div class="actions-section">
        <h2>Acciones Rápidas</h2>
        <div class="actions-grid">
          <button class="action-btn" @click="$router.push('/prestamos')">➕ Nuevo Préstamo</button>
          <button class="action-btn" @click="$router.push('/estudiantes')">👤 Registrar Estudiante</button>
          <button class="action-btn" @click="$router.push('/libros')">📘 Gestionar Libros</button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue';
import { API_URL } from '../config';

const usuario = ref(JSON.parse(localStorage.getItem('usuario') || '{}'));
const loading = ref(true);
const stats = ref({
  libros: 0,
  estudiantes: 0,
  prestamosActivos: 0
});

const cargarDatos = async () => {
  try {
    loading.value = true;
    const token = localStorage.getItem('token'); // Asumiendo que el token JWT se guarda aquí
    const headers = {
      'Content-Type': 'application/json',
      'Authorization': `Bearer ${token}`
    };
    
    // Hacemos peticiones a endpoints de conteo para mayor eficiencia
    const [resLibros, resEstudiantes, resPrestamos] = await Promise.all([
      fetch(`${API_URL}/libros/count`, { headers }),
      fetch(`${API_URL}/estudiantes/count`, { headers }),
      fetch(`${API_URL}/prestamos/count?estado=Activo`, { headers })
    ]);

    if (resLibros.ok) {
      const { count } = await resLibros.json();
      stats.value.libros = count;
    }
    
    if (resEstudiantes.ok) {
      const { count } = await resEstudiantes.json();
      stats.value.estudiantes = count;
    }

    if (resPrestamos.ok) {
      const { count } = await resPrestamos.json();
      stats.value.prestamosActivos = count;
    }

  } catch (error) {
    console.error("Error cargando datos del dashboard:", error);
    // Aquí podrías mostrar una notificación de error al usuario
  } finally {
    loading.value = false;
  }
};

onMounted(() => {
  cargarDatos();
});
</script>

<style scoped>
.dashboard-container { padding: 2rem; max-width: 1200px; margin: 0 auto; }
.dashboard-header { margin-bottom: 2rem; border-bottom: 1px solid #eee; padding-bottom: 1rem; }
.welcome-text { color: #666; font-size: 1.1rem; }

.stats-grid { display: grid; grid-template-columns: repeat(auto-fit, minmax(280px, 1fr)); gap: 1.5rem; margin-bottom: 3rem; }
.stat-card { background: white; padding: 1.5rem; border-radius: 12px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); display: flex; align-items: center; gap: 1.5rem; cursor: pointer; transition: transform 0.2s, box-shadow 0.2s; border-left: 5px solid #ddd; }
.stat-card:hover { transform: translateY(-5px); box-shadow: 0 8px 15px rgba(0,0,0,0.1); }

.stat-card.blue { border-left-color: #3498db; }
.stat-card.green { border-left-color: #2ecc71; }
.stat-card.orange { border-left-color: #f39c12; }

.icon { font-size: 2.5rem; }
.info h3 { margin: 0; font-size: 1rem; color: #888; text-transform: uppercase; letter-spacing: 1px; }
.number { font-size: 2rem; font-weight: bold; margin: 0.2rem 0; color: #2c3e50; }
.label { margin: 0; font-size: 0.9rem; color: #999; }

.actions-section h2 { color: #2c3e50; margin-bottom: 1rem; }
.actions-grid { display: flex; gap: 1rem; flex-wrap: wrap; }
.action-btn { padding: 1rem 2rem; background-color: #2c3e50; color: white; border: none; border-radius: 8px; font-size: 1rem; cursor: pointer; transition: background 0.2s; display: flex; align-items: center; gap: 0.5rem; }
.action-btn:hover { background-color: #34495e; }

.loading-state { text-align: center; padding: 3rem; color: #666; }
.spinner { border: 4px solid #f3f3f3; border-top: 4px solid #3498db; border-radius: 50%; width: 40px; height: 40px; animation: spin 1s linear infinite; margin: 0 auto 1rem; }

@keyframes spin { 0% { transform: rotate(0deg); } 100% { transform: rotate(360deg); } }
</style>
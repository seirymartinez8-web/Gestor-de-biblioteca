<template>
  <div class="crud-container">
    <h1>Gestión de Préstamos</h1>

    <!-- Formulario para agregar/editar -->
    <div class="form-section">
      <h2>{{ editingId ? 'Editar Préstamo' : 'Registrar Nuevo Préstamo' }}</h2>
      <form @submit.prevent="savePrestamo">
        <div class="form-row">
          <div class="form-group">
            <label for="id_libro">Libro:</label>
            <select
              id="id_libro"
              v-model.number="formData.id_libro"
              required
            >
              <option value="">-- Selecciona un libro --</option>
              <option
                v-for="libro in libros"
                :key="libro.id_libro"
                :value="libro.id_libro"
                :disabled="libro.cantidad <= 0"
              >
                {{ libro.titulo }} {{ libro.cantidad > 0 ? `(${libro.cantidad} disponible)` : '(Sin stock)' }}
              </option>
            </select>
          </div>
          <div class="form-group">
            <label for="id_estudiante">Estudiante:</label>
            <select
              id="id_estudiante"
              v-model.number="formData.id_estudiante"
              required
            >
              <option value="">-- Selecciona un estudiante --</option>
              <option
                v-for="estudiante in estudiantes"
                :key="estudiante.id_estudiante"
                :value="estudiante.id_estudiante"
              >
                {{ estudiante.nombre }}
              </option>
            </select>
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label for="fecha_prestamo">Fecha de Préstamo:</label>
            <input
              id="fecha_prestamo"
              v-model="formData.fecha_prestamo"
              type="date"
              required
            />
          </div>
          <div class="form-group">
            <label for="hora_prestamo">Hora de Préstamo:</label>
            <input
              id="hora_prestamo"
              v-model="formData.hora_prestamo"
              type="time"
              required
            />
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label for="fecha_devolucion">Fecha de Devolución:</label>
            <input
              id="fecha_devolucion"
              v-model="formData.fecha_devolucion"
              type="date"
            />
          </div>
          <div class="form-group">
            <label for="hora_devolucion">Hora de Devolución:</label>
            <input
              id="hora_devolucion"
              v-model="formData.hora_devolucion"
              type="time"
            />
          </div>
        </div>
        <div class="form-group">
          <label for="estado">Estado:</label>
          <select id="estado" v-model="formData.estado">
            <option value="Activo">Activo</option>
            <option value="Devuelto">Devuelto</option>
            <option value="Retrasado">Retrasado</option>
          </select>
        </div>
        <div class="button-group">
          <button type="submit" class="btn btn-primary">
            {{ editingId ? 'Actualizar' : 'Registrar' }}
          </button>
          <button type="button" class="btn btn-secondary" @click="resetForm" v-if="editingId">
            Cancelar
          </button>
        </div>
      </form>
    </div>

    <!-- Tabla de préstamos -->
    <div class="table-section">
      <h2>Lista de Préstamos</h2>
      <div v-if="loading" class="loading">Cargando...</div>
      <div v-else-if="prestamos.length === 0" class="empty-state">
        No hay préstamos registrados
      </div>
      <div v-else class="table-wrapper">
        <table class="table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Libro</th>
              <th>Estudiante</th>
              <th>Fecha y Hora Préstamo</th>
              <th>Fecha y Hora Devolución</th>
              <th>Estado</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="prestamo in prestamos" :key="prestamo.id_prestamo">
              <td>{{ prestamo.id_prestamo }}</td>
              <td>{{ prestamo.libro_titulo || 'N/A' }}</td>
              <td>{{ prestamo.estudiante_nombre || 'N/A' }}</td>
              <td>
                <span class="date-text">{{ formatDateOnly(prestamo.fecha_prestamo) }}</span>
                <span class="time-badge" v-if="prestamo.fecha_prestamo">{{ formatTimeOnly(prestamo.fecha_prestamo) }}</span>
              </td>
              <td>
                <span class="date-text">{{ prestamo.fecha_devolucion ? formatDateOnly(prestamo.fecha_devolucion) : '-' }}</span>
                <span class="time-badge" v-if="prestamo.fecha_devolucion">{{ formatTimeOnly(prestamo.fecha_devolucion) }}</span>
              </td>
              <td>
                <span :class="['estado-badge', prestamo.estado?.toLowerCase()]">
                  {{ prestamo.estado || '-' }}
                </span>
              </td>
              <td class="actions">
                <button class="btn btn-edit" @click="editPrestamo(prestamo)">Editar</button>
                <button class="btn btn-delete" @click="deletePrestamo(prestamo.id_prestamo)">
                  Eliminar
                </button>
              </td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>

    <!-- Mensaje de estado -->
    <div v-if="message" :class="['message', messageType]">
      {{ message }}
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { API_URL } from '../config'

const prestamos = ref([])
const libros = ref([])
const estudiantes = ref([])
const formData = ref({ 
  id_libro: null,
  id_estudiante: null,
  fecha_prestamo: '',
  hora_prestamo: '',
  fecha_devolucion: '',
  hora_devolucion: '',
  estado: 'Activo'
})
const editingId = ref(null)
const loading = ref(false)
const message = ref('')
const messageType = ref('')

// Formatear fecha y hora por separado
const formatDateOnly = (dateString) => {
  if (!dateString) return '-'
  const partes = String(dateString).split('T')
  const fecha = partes[0] || ''
  if (!fecha) return '-'
  const [año, mes, dia] = fecha.split('-')
  return `${dia}/${mes}/${año}`
}

const formatTimeOnly = (dateString) => {
  if (!dateString) return ''
  const partes = String(dateString).split('T')
  const hora = partes[1] ? partes[1].substring(0, 5) : ''
  return hora ? `${hora}` : ''
}

// Cargar libros
const loadLibros = async () => {
  try {
    const response = await fetch(`${API_URL}/libros`)
    if (!response.ok) throw new Error('Error al cargar libros')
    libros.value = await response.json()
  } catch (error) {
    console.error('Error al cargar libros:', error)
  }
}

// Cargar estudiantes
const loadEstudiantes = async () => {
  try {
    const response = await fetch(`${API_URL}/estudiantes`)
    if (!response.ok) throw new Error('Error al cargar estudiantes')
    estudiantes.value = await response.json()
  } catch (error) {
    console.error('Error al cargar estudiantes:', error)
  }
}

// Cargar préstamos
const loadPrestamos = async () => {
  loading.value = true
  try {
    const response = await fetch(`${API_URL}/prestamos`)
    if (!response.ok) throw new Error('Error al cargar préstamos')
    prestamos.value = await response.json()
    message.value = ''
  } catch (error) {
    showMessage('Error al cargar préstamos: ' + error.message, 'error')
  } finally {
    loading.value = false
  }
}

// Guardar o actualizar
const savePrestamo = async () => {
  try {
    // Validar selecciones
    if (!formData.value.id_libro || !formData.value.id_estudiante) {
      showMessage('Por favor selecciona un libro y un estudiante', 'error')
      return
    }

    if (!formData.value.fecha_prestamo || !formData.value.hora_prestamo) {
      showMessage('La fecha y hora de préstamo son obligatorias', 'error')
      return
    }

    // Validar que hay stock disponible (solo si es nuevo préstamo)
    if (!editingId.value) {
      const libroSeleccionado = libros.value.find(l => l.id_libro === formData.value.id_libro)
      if (!libroSeleccionado) {
        showMessage('Libro no encontrado', 'error')
        return
      }
      if (libroSeleccionado.cantidad <= 0) {
        showMessage(`No hay copias disponibles de "${libroSeleccionado.titulo}"`, 'error')
        return
      }
    }

    const method = editingId.value ? 'PUT' : 'POST'
    const endpoint = editingId.value ? `/prestamos/${editingId.value}` : '/prestamos'

    // Concatenar fecha y hora
    const fecha_prestamo_completa = `${formData.value.fecha_prestamo}T${formData.value.hora_prestamo}:00`
    const fecha_devolucion_completa = formData.value.fecha_devolucion && formData.value.hora_devolucion 
      ? `${formData.value.fecha_devolucion}T${formData.value.hora_devolucion}:00`
      : null

    const payload = {
      id_libro: formData.value.id_libro,
      id_estudiante: formData.value.id_estudiante,
      fecha_prestamo: fecha_prestamo_completa,
      fecha_devolucion: fecha_devolucion_completa,
      estado: formData.value.estado
    }

    const response = await fetch(`${API_URL}${endpoint}`, {
      method,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    })

    if (!response.ok) {
      const errorData = await response.json()
      throw new Error(errorData.detail || 'Error al guardar')
    }

    showMessage(
      editingId.value ? 'Préstamo actualizado correctamente' : 'Préstamo registrado correctamente',
      'success'
    )
    resetForm()
    await loadPrestamos()
  } catch (error) {
    showMessage('Error: ' + error.message, 'error')
  }
}

// Editar
const editPrestamo = (prestamo) => {
  // Partir la fecha_prestamo en fecha y hora (formato: 2026-02-11T14:30:00)
  const partes_prestamo = prestamo.fecha_prestamo.split('T')
  const fecha = partes_prestamo[0] || ''
  const hora = partes_prestamo[1] ? partes_prestamo[1].substring(0, 5) : ''

  let fecha_devolucion = ''
  let hora_devolucion = ''
  if (prestamo.fecha_devolucion) {
    const partes_devolucion = prestamo.fecha_devolucion.split('T')
    fecha_devolucion = partes_devolucion[0] || ''
    hora_devolucion = partes_devolucion[1] ? partes_devolucion[1].substring(0, 5) : ''
  }

  editingId.value = prestamo.id_prestamo
  formData.value = {
    id_libro: prestamo.id_libro,
    id_estudiante: prestamo.id_estudiante,
    fecha_prestamo: fecha,
    hora_prestamo: hora,
    fecha_devolucion: fecha_devolucion,
    hora_devolucion: hora_devolucion,
    estado: prestamo.estado || 'Activo'
  }
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Eliminar
const deletePrestamo = async (id) => {
  if (!confirm('¿Estás seguro de que deseas eliminar este préstamo?')) return

  try {
    const response = await fetch(`${API_URL}/prestamos/${id}`, {
      method: 'DELETE'
    })

    if (!response.ok) throw new Error('Error al eliminar')

    showMessage('Préstamo eliminado correctamente', 'success')
    await loadPrestamos()
  } catch (error) {
    showMessage('Error: ' + error.message, 'error')
  }
}

// Limpiar formulario
const resetForm = () => {
  formData.value = {
    id_libro: null,
    id_estudiante: null,
    fecha_prestamo: '',
    hora_prestamo: '',
    fecha_devolucion: '',
    hora_devolucion: '',
    estado: 'Activo'
  }
  editingId.value = null
}

// Mostrar mensaje
const showMessage = (text, type) => {
  message.value = text
  messageType.value = type
  setTimeout(() => {
    message.value = ''
  }, 4000)
}

// Cargar datos al montar
onMounted(async () => {
  await loadLibros()
  await loadEstudiantes()
  await loadPrestamos()
})
</script>

<style scoped>
.crud-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
  font-family: Arial, sans-serif;
}

h1 {
  color: #333;
  text-align: center;
  margin-bottom: 30px;
}

h2 {
  color: #555;
  font-size: 1.3em;
  margin-bottom: 15px;
  border-bottom: 2px solid #9b59b6;
  padding-bottom: 10px;
}

.form-section {
  background: #f9f9f9;
  padding: 20px;
  border-radius: 8px;
  margin-bottom: 30px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.form-group {
  margin-bottom: 15px;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 15px;
}

label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
  color: #333;
}

input[type='date'],
select {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1em;
  box-sizing: border-box;
  font-family: Arial, sans-serif;
}

input[type='date']:focus,
select:focus {
  outline: none;
  border-color: #9b59b6;
  box-shadow: 0 0 5px rgba(155, 89, 182, 0.3);
}

.button-group {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  font-size: 1em;
  cursor: pointer;
  transition: background-color 0.3s;
}

.btn-primary {
  background-color: #9b59b6;
  color: white;
}

.btn-primary:hover {
  background-color: #8e44ad;
}

.btn-secondary {
  background-color: #999;
  color: white;
}

.btn-secondary:hover {
  background-color: #777;
}

.btn-edit {
  background-color: #42b883;
  color: white;
  padding: 6px 12px;
  font-size: 0.9em;
}

.btn-edit:hover {
  background-color: #369970;
}

.btn-delete {
  background-color: #e74c3c;
  color: white;
  padding: 6px 12px;
  font-size: 0.9em;
}

.btn-delete:hover {
  background-color: #c0392b;
}

.table-section {
  margin-top: 30px;
}

.loading,
.empty-state {
  text-align: center;
  padding: 40px;
  color: #000;
  font-size: 1.1em;
}

.table-wrapper {
  overflow-x: auto;
}

.table {
  width: 100%;
  border-collapse: collapse;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.table thead {
  background-color: #9b59b6;
  color: white;
}

.table th {
  padding: 15px;
  text-align: left;
  font-weight: bold;
}

.table td {
  padding: 12px 15px;
  border-bottom: 1px solid #ddd;
  color: #000;
}

.table tbody tr:hover {
  background-color: #f5f5f5;
}

.actions {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}

.estado-badge {
  display: inline-block;
  padding: 5px 10px;
  border-radius: 4px;
  font-size: 0.9em;
  font-weight: bold;
  text-align: center;
  min-width: 80px;
}

.estado-badge.activo {
  background-color: #d4edda;
  color: #155724;
}

.estado-badge.devuelto {
  background-color: #cfe2ff;
  color: #084298;
}

.estado-badge.retrasado {
  background-color: #f8d7da;
  color: #721c24;
}

.time-badge {
  display: inline-block;
  margin-left: 8px;
  background: linear-gradient(90deg,#123a68,#1c5aa6);
  color: #fff;
  padding: 4px 8px;
  border-radius: 12px;
  font-size: 0.85em;
  font-weight: 700;
  letter-spacing: 0.02em;
}

.date-text {
  font-weight: 600;
  color: #0b1f3a;
}

input[type='time'], .time-input {
  padding: 8px 10px;
  border: 1px solid #ddd;
  border-radius: 6px;
  background: linear-gradient(180deg,#fff,#f3f6fb);
}

.message {
  margin-top: 20px;
  padding: 15px;
  border-radius: 4px;
  text-align: center;
  font-weight: bold;
}

.message.success {
  background-color: #d4edda;
  color: #155724;
  border: 1px solid #c3e6cb;
}

.message.error {
  background-color: #f8d7da;
  color: #721c24;
  border: 1px solid #f5c6cb;
}

@media (max-width: 768px) {
  .crud-container {
    padding: 10px;
  }

  .form-row {
    grid-template-columns: 1fr;
  }

  .table {
    font-size: 0.9em;
  }

  .table th,
  .table td {
    padding: 8px;
  }

  .actions {
    flex-direction: column;
  }

  .btn-edit,
  .btn-delete {
    width: 100%;
  }
}
</style>

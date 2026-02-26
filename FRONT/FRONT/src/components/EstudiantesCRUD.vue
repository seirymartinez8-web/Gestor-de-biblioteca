<template>
  <div class="crud-container">
    <h1>Gestión de Estudiantes</h1>

    <!-- Formulario para agregar/editar -->
    <div class="form-section">
      <h2>{{ editingId ? 'Editar Estudiante' : 'Agregar Nuevo Estudiante' }}</h2>
      <form @submit.prevent="saveEstudiante">
        <div class="form-group">
          <label for="nombre">Nombre:</label>
          <input
            id="nombre"
            v-model="formData.nombre"
            type="text"
            placeholder="Nombre completo"
            required
          />
        </div>
        <div class="form-row">
          <div class="form-group">
            <label for="carrera">Carrera:</label>
            <input
              id="carrera"
              v-model="formData.carrera"
              type="text"
              placeholder="Ej: Ingeniería en Sistemas"
            />
          </div>
          <div class="form-group">
            <label for="email">Email:</label>
            <input
              id="email"
              v-model="formData.email"
              type="email"
              placeholder="correo@ejemplo.com"
            />
          </div>
        </div>
        <div class="button-group">
          <button type="submit" class="btn btn-primary">
            {{ editingId ? 'Actualizar' : 'Agregar' }}
          </button>
          <button type="button" class="btn btn-secondary" @click="resetForm" v-if="editingId">
            Cancelar
          </button>
        </div>
      </form>
    </div>

    <!-- Tabla de estudiantes -->
    <div class="table-section">
      <h2>Lista de Estudiantes</h2>
      <div v-if="loading" class="loading">Cargando...</div>
      <div v-else-if="estudiantes.length === 0" class="empty-state">
        No hay estudiantes registrados
      </div>
      <div v-else class="table-wrapper">
        <table class="table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Nombre</th>
              <th>Carrera</th>
              <th>Email</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="estudiante in estudiantes" :key="estudiante.id_estudiante">
              <td>{{ estudiante.id_estudiante }}</td>
              <td>{{ estudiante.nombre }}</td>
              <td>{{ estudiante.carrera || '-' }}</td>
              <td>{{ estudiante.email || '-' }}</td>
              <td class="actions">
                <button class="btn btn-edit" @click="editEstudiante(estudiante)">Editar</button>
                <button class="btn btn-delete" @click="deleteEstudiante(estudiante.id_estudiante)">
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

const estudiantes = ref([])
const formData = ref({ 
  nombre: '',
  carrera: '',
  email: ''
})
const editingId = ref(null)
const loading = ref(false)
const message = ref('')
const messageType = ref('')

// Cargar estudiantes
const loadEstudiantes = async () => {
  loading.value = true
  try {
    const response = await fetch(`${API_URL}/estudiantes`)
    if (!response.ok) throw new Error('Error al cargar estudiantes')
    estudiantes.value = await response.json()
    message.value = ''
  } catch (error) {
    showMessage('Error al cargar estudiantes: ' + error.message, 'error')
  } finally {
    loading.value = false
  }
}

// Guardar o actualizar
const saveEstudiante = async () => {
  try {
    const method = editingId.value ? 'PUT' : 'POST'
    const endpoint = editingId.value ? `/estudiantes/${editingId.value}` : '/estudiantes'

    const payload = {
      nombre: formData.value.nombre,
      carrera: formData.value.carrera,
      email: formData.value.email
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
      editingId.value ? 'Estudiante actualizado correctamente' : 'Estudiante agregado correctamente',
      'success'
    )
    resetForm()
    await loadEstudiantes()
  } catch (error) {
    showMessage('Error: ' + error.message, 'error')
  }
}

// Editar
const editEstudiante = (estudiante) => {
  editingId.value = estudiante.id_estudiante
  formData.value = {
    nombre: estudiante.nombre,
    carrera: estudiante.carrera || '',
    email: estudiante.email || ''
  }
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Eliminar
const deleteEstudiante = async (id) => {
  if (!confirm('¿Estás seguro de que deseas eliminar este estudiante?')) return

  try {
    const response = await fetch(`${API_URL}/estudiantes/${id}`, {
      method: 'DELETE'
    })

    if (!response.ok) throw new Error('Error al eliminar')

    showMessage('Estudiante eliminado correctamente', 'success')
    await loadEstudiantes()
  } catch (error) {
    showMessage('Error: ' + error.message, 'error')
  }
}

// Limpiar formulario
const resetForm = () => {
  formData.value = {
    nombre: '',
    carrera: '',
    email: ''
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
onMounted(() => {
  loadEstudiantes()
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
  border-bottom: 2px solid #e74c3c;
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

input[type='text'],
input[type='email'],
select {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1em;
  box-sizing: border-box;
  font-family: Arial, sans-serif;
}

input[type='text']:focus,
input[type='email']:focus,
select:focus {
  outline: none;
  border-color: #e74c3c;
  box-shadow: 0 0 5px rgba(231, 76, 60, 0.3);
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
  background-color: #e74c3c;
  color: white;
}

.btn-primary:hover {
  background-color: #c0392b;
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
  background-color: #e74c3c;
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

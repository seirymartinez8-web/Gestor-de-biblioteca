<template>
  <div class="crud-container">
    <h1>Gestión de Autores</h1>

    <!-- Formulario para agregar/editar -->
    <div class="form-section">
      <h2>{{ editingId ? 'Editar Autor' : 'Agregar Nuevo Autor' }}</h2>
      <form @submit.prevent="saveAutor">
        <div class="form-group">
          <label for="nombre">Nombre:</label>
          <input
            id="nombre"
            v-model="formData.nombre"
            type="text"
            placeholder="Nombre del autor"
            required
          />
        </div>
        <div class="form-group">
          <label for="nacionalidad">Nacionalidad:</label>
          <input
            id="nacionalidad"
            v-model="formData.nacionalidad"
            type="text"
            placeholder="Nacionalidad"
          />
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

    <!-- Tabla de autores -->
    <div class="table-section">
      <h2>Lista de Autores</h2>
      <div v-if="loading" class="loading">Cargando...</div>
      <div v-else-if="autores.length === 0" class="empty-state">
        No hay autores registrados
      </div>
      <table v-else class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Nombre</th>
            <th>Nacionalidad</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="autor in autores" :key="autor.id_autor">
            <td>{{ autor.id_autor }}</td>
            <td>{{ autor.nombre }}</td>
            <td>{{ autor.nacionalidad || '-' }}</td>
            <td class="actions">
              <button class="btn btn-edit" @click="editAutor(autor)">Editar</button>
              <button class="btn btn-delete" @click="deleteAutor(autor.id_autor)">Eliminar</button>
            </td>
          </tr>
        </tbody>
      </table>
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

const autores = ref([])
const formData = ref({ nombre: '', nacionalidad: '' })
const editingId = ref(null)
const loading = ref(false)
const message = ref('')
const messageType = ref('')

// Cargar autores
const loadAutores = async () => {
  loading.value = true
  try {
    const response = await fetch(`${API_URL}/autores`)
    if (!response.ok) throw new Error('Error al cargar autores')
    autores.value = await response.json()
    message.value = ''
  } catch (error) {
    showMessage('Error al cargar autores: ' + error.message, 'error')
  } finally {
    loading.value = false
  }
}

// Guardar o actualizar
const saveAutor = async () => {
  try {
    const method = editingId.value ? 'PUT' : 'POST'
    const endpoint = editingId.value ? `/autores/${editingId.value}` : '/autores'

    const response = await fetch(`${API_URL}${endpoint}`, {
      method,
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(formData.value)
    })

    if (!response.ok) {
      // Intentar obtener el mensaje de error del servidor
      const errorData = await response.json()
      throw new Error(errorData.detail || 'Error al guardar')
    }

    showMessage(
      editingId.value ? 'Autor actualizado correctamente' : 'Autor agregado correctamente',
      'success'
    )
    resetForm()
    await loadAutores()
  } catch (error) {
    showMessage('Error: ' + error.message, 'error')
  }
}

// Editar
const editAutor = (autor) => {
  editingId.value = autor.id_autor
  formData.value = {
    nombre: autor.nombre,
    nacionalidad: autor.nacionalidad || ''
  }
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Eliminar
const deleteAutor = async (id) => {
  if (!confirm('¿Estás seguro de que deseas eliminar este autor?')) return

  try {
    console.log('Intentando eliminar autor con ID:', id)
    const response = await fetch(`${API_URL}/autores/${id}`, {
      method: 'DELETE'
    })

    console.log('Respuesta DELETE:', response.status, response.statusText)

    if (!response.ok) {
      const errorData = await response.json()
      throw new Error(errorData.detail || 'Error al eliminar')
    }

    showMessage('Autor eliminado correctamente', 'success')
    await loadAutores()
  } catch (error) {
    console.error('Error al eliminar autor:', error)
    showMessage('Error: ' + error.message, 'error')
  }
}

// Limpiar formulario
const resetForm = () => {
  formData.value = { nombre: '', nacionalidad: '' }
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
  loadAutores()
})
</script>

<style scoped>
.crud-container {
  max-width: 1000px;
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
  border-bottom: 2px solid #42b883;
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

label {
  display: block;
  margin-bottom: 5px;
  font-weight: bold;
  color: #333;
}

input[type='text'] {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1em;
  box-sizing: border-box;
}

input[type='text']:focus {
  outline: none;
  border-color: #42b883;
  box-shadow: 0 0 5px rgba(66, 184, 131, 0.3);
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
  background-color: #42b883;
  color: white;
}

.btn-primary:hover {
  background-color: #369970;
}

.btn-secondary {
  background-color: #999;
  color: white;
}

.btn-secondary:hover {
  background-color: #777;
}

.btn-edit {
  background-color: #4a90e2;
  color: white;
  padding: 6px 12px;
  font-size: 0.9em;
}

.btn-edit:hover {
  background-color: #357abd;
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

.table {
  width: 100%;
  border-collapse: collapse;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.table thead {
  background-color: #42b883;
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

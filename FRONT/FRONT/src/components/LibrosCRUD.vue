<template>
  <div class="crud-container">
    <h1>Gestión de Libros</h1>

    <!-- Formulario para agregar/editar -->
    <div class="form-section">
      <h2>{{ editingId ? 'Editar Libro' : 'Agregar Nuevo Libro' }}</h2>
      <form @submit.prevent="saveLibro">
        <div class="form-group">
          <label for="titulo">Título:</label>
          <input
            id="titulo"
            v-model="formData.titulo"
            type="text"
            placeholder="Título del libro"
            required
          />
        </div>
        <div class="form-row">
          <div class="form-group">
            <label for="anio_publicacion">Año de Publicación:</label>
            <input
              id="anio_publicacion"
              v-model.number="formData.anio_publicacion"
              type="number"
              placeholder="2024"
              min="1000"
              max="2100"
            />
          </div>
          <div class="form-group">
            <label for="genero">Género:</label>
            <input
              id="genero"
              v-model="formData.genero"
              type="text"
              placeholder="Ej: Ficción, Romance, etc."
            />
          </div>
        </div>
        <div class="form-row">
          <div class="form-group">
            <label for="isbn">ISBN:</label>
            <input
              id="isbn"
              v-model="formData.isbn"
              type="text"
              placeholder="Ej: 978-1-234567-89-0"
            />
          </div>
          <div class="form-group">
            <label for="cantidad">Cantidad en stock:</label>
            <input
              id="cantidad"
              v-model.number="formData.cantidad"
              type="number"
              min="0"
              placeholder="Ej: 12"
            />
          </div>
          <div class="form-group">
            <label for="id_autor">Autor:</label>
            <select
              id="id_autor"
              v-model.number="formData.id_autor"
              required
            >
              <option value="">-- Selecciona un autor --</option>
              <option
                v-for="autor in autores"
                :key="autor.id_autor"
                :value="autor.id_autor"
              >
                {{ autor.nombre }}
              </option>
            </select>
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

    <!-- Tabla de libros -->
    <div class="table-section">
      <h2>Lista de Libros</h2>
      <div v-if="loading" class="loading">Cargando...</div>
      <div v-else-if="libros.length === 0" class="empty-state">
        No hay libros registrados
      </div>
      <div v-else class="table-wrapper">
        <table class="table">
          <thead>
            <tr>
              <th>ID</th>
              <th>Título</th>
              <th>Autor</th>
              <th>Año</th>
              <th>Género</th>
              <th>ISBN</th>
              <th>Stock</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="libro in libros" :key="libro.id_libro">
              <td>{{ libro.id_libro }}</td>
              <td>{{ libro.titulo }}</td>
              <td>{{ libro.autor_nombre || 'N/A' }}</td>
              <td>{{ libro.anio_publicacion || '-' }}</td>
              <td>{{ libro.genero || '-' }}</td>
              <td>{{ libro.isbn || '-' }}</td>
              <td>{{ libro.cantidad ?? 0 }}</td>
              <td class="actions">
                <button class="btn btn-edit" @click="editLibro(libro)">Editar</button>
                <button class="btn btn-delete" @click="deleteLibro(libro.id_libro)">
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

const libros = ref([])
const autores = ref([])
const formData = ref({ 
  titulo: '',
  anio_publicacion: null,
  genero: '',
  isbn: '',
  cantidad: 0,
  id_autor: null
})
const editingId = ref(null)
const loading = ref(false)
const message = ref('')
const messageType = ref('')

// Cargar autores para el select
const loadAutores = async () => {
  try {
    const response = await fetch(`${API_URL}/autores`)
    if (!response.ok) throw new Error('Error al cargar autores')
    autores.value = await response.json()
  } catch (error) {
    console.error('Error al cargar autores:', error)
    showMessage('Error al cargar autores', 'error')
  }
}

// Cargar libros
const loadLibros = async () => {
  loading.value = true
  try {
    const response = await fetch(`${API_URL}/libros`)
    if (!response.ok) throw new Error('Error al cargar libros')
    libros.value = await response.json()
    message.value = ''
  } catch (error) {
    showMessage('Error al cargar libros: ' + error.message, 'error')
  } finally {
    loading.value = false
  }
}

// Guardar o actualizar
const saveLibro = async () => {
  try {
    // Validar que el autor esté seleccionado
    if (!formData.value.id_autor) {
      showMessage('Por favor selecciona un autor', 'error')
      return
    }

    const method = editingId.value ? 'PUT' : 'POST'
    const endpoint = editingId.value ? `/libros/${editingId.value}` : '/libros'

    const payload = {
      titulo: formData.value.titulo,
      anio_publicacion: formData.value.anio_publicacion,
      genero: formData.value.genero,
      isbn: formData.value.isbn,
      cantidad: formData.value.cantidad,
      id_autor: formData.value.id_autor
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
      editingId.value ? 'Libro actualizado correctamente' : 'Libro agregado correctamente',
      'success'
    )
    resetForm()
    await loadLibros()
  } catch (error) {
    showMessage('Error: ' + error.message, 'error')
  }
}

// Editar
const editLibro = (libro) => {
  editingId.value = libro.id_libro
  formData.value = {
    titulo: libro.titulo,
    anio_publicacion: libro.anio_publicacion,
    genero: libro.genero,
    isbn: libro.isbn,
    cantidad: libro.cantidad ?? 0,
    id_autor: libro.id_autor
  }
  window.scrollTo({ top: 0, behavior: 'smooth' })
}

// Eliminar
const deleteLibro = async (id) => {
  if (!confirm('¿Estás seguro de que deseas eliminar este libro?')) return

  try {
    const response = await fetch(`${API_URL}/libros/${id}`, {
      method: 'DELETE'
    })

    if (!response.ok) throw new Error('Error al eliminar')

    showMessage('Libro eliminado correctamente', 'success')
    await loadLibros()
  } catch (error) {
    showMessage('Error: ' + error.message, 'error')
  }
}

// Limpiar formulario
const resetForm = () => {
  formData.value = {
    titulo: '',
    anio_publicacion: null,
    genero: '',
    isbn: '',
    cantidad: 0,
    id_autor: null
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
  await loadAutores()
  await loadLibros()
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
  border-bottom: 2px solid #4a90e2;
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
input[type='number'],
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
input[type='number']:focus,
select:focus {
  outline: none;
  border-color: #4a90e2;
  box-shadow: 0 0 5px rgba(74, 144, 226, 0.3);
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
  background-color: #4a90e2;
  color: white;
}

.btn-primary:hover {
  background-color: #357abd;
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
  background-color: #4a90e2;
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

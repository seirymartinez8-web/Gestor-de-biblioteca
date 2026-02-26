<script setup>
import { ref, onMounted } from 'vue'
import axios from 'axios'

import { API_URL as API_BASE } from '../config'

const usuarios = ref([])
const showForm = ref(false)
const editingId = ref(null)
const message = ref('')
const messageType = ref('')

const form = ref({
  usuario: '',
  email: '',
  password: '',
  rol: 'usuario',
  estado: 1
})

onMounted(() => {
  fetchUsuarios()
})

const fetchUsuarios = async () => {
  try {
    const response = await axios.get(`${API_BASE}/usuarios`)
    usuarios.value = response.data
    showMessage('Usuarios cargados correctamente', 'success')
  } catch (error) {
    showMessage('Error al cargar usuarios: ' + error.message, 'error')
  }
}

const openForm = (usuario = null) => {
  if (usuario) {
    editingId.value = usuario.id
    form.value = { ...usuario, password: '' }
  } else {
    editingId.value = null
    form.value = {
      usuario: '',
      email: '',
      password: '',
      rol: 'usuario',
      estado: 1
    }
  }
  showForm.value = true
}

const closeForm = () => {
  showForm.value = false
  editingId.value = null
  form.value = {
    usuario: '',
    email: '',
    password: '',
    rol: 'usuario',
    estado: 1
  }
}

const saveUsuario = async () => {
  if (!form.value.usuario || !form.value.email || (!editingId.value && !form.value.password)) {
    showMessage('Por favor completa todos los campos requeridos', 'error')
    return
  }

  try {
    if (editingId.value) {
      const response = await axios.put(
        `${API_BASE}/usuarios/${editingId.value}`,
        form.value
      )
      const index = usuarios.value.findIndex(u => u.id === editingId.value)
      if (index > -1) {
        usuarios.value[index] = response.data[0]
      }
      showMessage('Usuario actualizado correctamente', 'success')
    } else {
      const response = await axios.post(`${API_BASE}/usuarios`, form.value)
      usuarios.value.push(response.data[0])
      showMessage('Usuario creado correctamente', 'success')
    }
    closeForm()
  } catch (error) {
    showMessage('Error al guardar usuario: ' + error.message, 'error')
  }
}

const deleteUsuario = async (id) => {
  if (!confirm('¿Estás seguro de que deseas eliminar este usuario?')) {
    return
  }

  try {
    await axios.delete(`${API_BASE}/usuarios/${id}`)
    usuarios.value = usuarios.value.filter(u => u.id !== id)
    showMessage('Usuario eliminado correctamente', 'success')
  } catch (error) {
    showMessage('Error al eliminar usuario: ' + error.message, 'error')
  }
}

const showMessage = (text, type) => {
  message.value = text
  messageType.value = type
  setTimeout(() => {
    message.value = ''
  }, 3000)
}

const toggleEstado = async (usuario) => {
  try {
    const updatedUser = { ...usuario, estado: usuario.estado ? 0 : 1 }
    const response = await axios.put(
      `${API_BASE}/usuarios/${usuario.id}`,
      updatedUser
    )
    const index = usuarios.value.findIndex(u => u.id === usuario.id)
    if (index > -1) {
      usuarios.value[index] = response.data[0]
    }
    showMessage('Estado actualizado correctamente', 'success')
  } catch (error) {
    showMessage('Error al actualizar estado: ' + error.message, 'error')
  }
}

const getRolBadgeClass = (rol) => {
  const roles = {
    'admin': 'badge-admin',
    'moderador': 'badge-moderador',
    'usuario': 'badge-usuario'
  }
  return roles[rol] || 'badge-usuario'
}
</script>

<template>
  <div class="crud-container">
    <div class="crud-header">
      <h1>Gestión de Usuarios</h1>
      <button @click="openForm()" class="btn btn-primary">+ Nuevo Usuario</button>
    </div>

    <div v-if="message" :class="['message', messageType]">
      {{ message }}
    </div>

    <div v-if="showForm" class="modal-overlay" @click="closeForm">
      <div class="modal" @click.stop>
        <div class="modal-header">
          <h2>{{ editingId ? 'Editar Usuario' : 'Nuevo Usuario' }}</h2>
          <button @click="closeForm" class="btn-close">×</button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label>Usuario *</label>
            <input v-model="form.usuario" type="text" placeholder="Nombre de usuario" />
          </div>
          <div class="form-group">
            <label>Email *</label>
            <input v-model="form.email" type="email" placeholder="correo@ejemplo.com" />
          </div>
          <div class="form-group" v-if="!editingId">
            <label>Contraseña *</label>
            <input v-model="form.password" type="password" placeholder="Ingresa la contraseña" />
          </div>
          <div class="form-group">
            <label>Rol</label>
            <select v-model="form.rol">
              <option value="usuario">Usuario</option>
              <option value="moderador">Moderador</option>
              <option value="admin">Administrador</option>
            </select>
          </div>
          <div class="form-group">
            <label class="checkbox-label">
              <input v-model.number="form.estado" type="checkbox" :true-value="1" :false-value="0" />
              Activo
            </label>
          </div>
        </div>
        <div class="modal-footer">
          <button @click="closeForm" class="btn btn-secondary">Cancelar</button>
          <button @click="saveUsuario" class="btn btn-primary">Guardar</button>
        </div>
      </div>
    </div>

    <div class="table-responsive">
      <table class="crud-table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Usuario</th>
            <th>Email</th>
            <th>Rol</th>
            <th>Estado</th>
            <th>Fecha Creación</th>
            <th>Acciones</th>
          </tr>
        </thead>
        <tbody>
          <tr v-if="usuarios.length === 0">
            <td colspan="7" class="text-center">No hay usuarios registrados</td>
          </tr>
          <tr v-for="usuario in usuarios" :key="usuario.id">
            <td>{{ usuario.id }}</td>
            <td>{{ usuario.usuario }}</td>
            <td>{{ usuario.email }}</td>
            <td>
              <span :class="['badge', getRolBadgeClass(usuario.rol)]">
                {{ usuario.rol }}
              </span>
            </td>
            <td>
              <button
                @click="toggleEstado(usuario)"
                :class="['btn-estado', usuario.estado ? 'activo' : 'inactivo']"
              >
                {{ usuario.estado ? 'Activo' : 'Inactivo' }}
              </button>
            </td>
            <td>{{ new Date(usuario.fecha_creacion).toLocaleDateString() }}</td>
            <td class="actions">
              <button @click="openForm(usuario)" class="btn btn-sm btn-edit">Editar</button>
              <button @click="deleteUsuario(usuario.id)" class="btn btn-sm btn-delete">Eliminar</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<style scoped>
.crud-container {
  padding: 30px;
  max-width: 1200px;
  margin: 0 auto;
}

.crud-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 30px;
}

.crud-header h1 {
  margin: 0;
  color: #2c3e50;
  font-size: 2em;
}

.message {
  padding: 15px;
  border-radius: 4px;
  margin-bottom: 20px;
  font-weight: 500;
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

.table-responsive {
  overflow-x: auto;
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.crud-table {
  width: 100%;
  border-collapse: collapse;
}

.crud-table th {
  background-color: #2c3e50;
  color: white;
  padding: 15px;
  text-align: left;
  font-weight: 600;
  border-bottom: 3px solid #42b883;
}

.crud-table td {
  padding: 12px 15px;
  border-bottom: 1px solid #e0e0e0;
  color: #000;
}

.crud-table tbody tr:hover {
  background-color: #f9f9f9;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
}

.modal {
  background-color: white;
  border-radius: 8px;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
  width: 90%;
  max-width: 500px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-bottom: 1px solid #e0e0e0;
}

.modal-header h2 {
  margin: 0;
  color: #2c3e50;
}

.btn-close {
  background: none;
  border: none;
  font-size: 28px;
  cursor: pointer;
  color: #666;
}

.modal-body {
  padding: 20px;
}

.form-group {
  margin-bottom: 15px;
}

.form-group label {
  display: block;
  margin-bottom: 5px;
  color: #333;
  font-weight: 500;
}

.form-group input,
.form-group select {
  width: 100%;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 1em;
  box-sizing: border-box;
}

.form-group input:focus,
.form-group select:focus {
  outline: none;
  border-color: #42b883;
  box-shadow: 0 0 5px rgba(66, 184, 131, 0.3);
}

.checkbox-label {
  display: flex;
  align-items: center;
  cursor: pointer;
}

.checkbox-label input {
  width: auto;
  margin-right: 8px;
}

.modal-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  padding: 20px;
  border-top: 1px solid #e0e0e0;
}

.btn {
  padding: 10px 20px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-size: 1em;
  transition: all 0.3s ease;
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

.btn-sm {
  padding: 6px 12px;
  font-size: 0.9em;
}

.btn-edit {
  background-color: #3b8beb;
  color: white;
}

.btn-edit:hover {
  background-color: #2e6bb3;
}

.btn-delete {
  background-color: #dc3545;
  color: white;
}

.btn-delete:hover {
  background-color: #c82333;
}

.actions {
  display: flex;
  gap: 8px;
}

.badge {
  padding: 4px 8px;
  border-radius: 4px;
  font-size: 0.85em;
  font-weight: 600;
}

.badge-admin {
  background-color: #ff6b6b;
  color: white;
}

.badge-moderador {
  background-color: #ffd93d;
  color: #333;
}

.badge-usuario {
  background-color: #42b883;
  color: white;
}

.btn-estado {
  padding: 6px 12px;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-weight: 500;
  transition: all 0.3s ease;
}

.btn-estado.activo {
  background-color: #d4edda;
  color: #155724;
}

.btn-estado.inactivo {
  background-color: #f8d7da;
  color: #721c24;
}

.btn-estado:hover {
  opacity: 0.8;
}

.text-center {
  text-align: center;
  padding: 30px !important;
  color: #000;
}
</style>

<template>
  <div v-if="isOpen" class="modal-overlay" @click="closeModal">
    <div class="modal-content" @click.stop>
      <div class="modal-header">
        <h2>Cambiar Contraseña</h2>
        <button @click="closeModal" class="close-btn">✕</button>
      </div>

      <form @submit.prevent="handleChangePassword" class="change-password-form">
        <div class="form-group">
          <label for="current-password">Contraseña Actual:</label>
          <div class="password-input-group">
            <input
              id="current-password"
              v-model="form.password_actual"
              :type="showCurrentPassword ? 'text' : 'password'"
              placeholder="Ingresa tu contraseña actual"
              required
            />
            <button
              type="button"
              @click="showCurrentPassword = !showCurrentPassword"
              class="toggle-password"
              :title="showCurrentPassword ? 'Ocultar' : 'Mostrar'"
            >
              {{ showCurrentPassword ? '👁️' : '👁️‍🗨️' }}
            </button>
          </div>
        </div>

        <div class="form-group">
          <label for="new-password">Nueva Contraseña:</label>
          <div class="password-input-group">
            <input
              id="new-password"
              v-model="form.password_nueva"
              :type="showNewPassword ? 'text' : 'password'"
              placeholder="Ingresa tu nueva contraseña"
              required
            />
            <button
              type="button"
              @click="showNewPassword = !showNewPassword"
              class="toggle-password"
              :title="showNewPassword ? 'Ocultar' : 'Mostrar'"
            >
              {{ showNewPassword ? '👁️' : '👁️‍🗨️' }}
            </button>
          </div>
        </div>

        <div class="form-group">
          <label for="confirm-password">Confirmar Nueva Contraseña:</label>
          <div class="password-input-group">
            <input
              id="confirm-password"
              v-model="form.password_confirmar"
              :type="showConfirmPassword ? 'text' : 'password'"
              placeholder="Confirma tu nueva contraseña"
              required
            />
            <button
              type="button"
              @click="showConfirmPassword = !showConfirmPassword"
              class="toggle-password"
              :title="showConfirmPassword ? 'Ocultar' : 'Mostrar'"
            >
              {{ showConfirmPassword ? '👁️' : '👁️‍🗨️' }}
            </button>
          </div>
        </div>

        <div v-if="error" class="error-message">
          {{ error }}
        </div>

        <div v-if="success" class="success-message">
          {{ success }}
        </div>

        <div class="form-actions">
          <button
            type="button"
            @click="closeModal"
            class="btn-cancel"
          >
            Cancelar
          </button>
          <button
            type="submit"
            :disabled="loading"
            class="btn-submit"
          >
            {{ loading ? 'Cambiando...' : 'Cambiar Contraseña' }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script>
import { defineComponent } from 'vue'
import { API_URL } from '../config'

export default defineComponent({
  name: 'ChangePasswordModal',
  props: {
    isOpen: {
      type: Boolean,
      required: true,
    },
    usuarioId: {
      type: Number,
      required: true,
    },
  },
  emits: ['close'],
  data() {
    return {
      form: {
        password_actual: '',
        password_nueva: '',
        password_confirmar: '',
      },
      showCurrentPassword: false,
      showNewPassword: false,
      showConfirmPassword: false,
      loading: false,
      error: null,
      success: null,
    }
  },
  methods: {
    async handleChangePassword() {
      this.error = null
      this.success = null

      // Validaciones
      if (!this.form.password_actual.trim()) {
        this.error = 'Debes ingresar tu contraseña actual'
        return
      }

      if (!this.form.password_nueva.trim()) {
        this.error = 'Debes ingresar una nueva contraseña'
        return
      }

      if (this.form.password_nueva.length < 6) {
        this.error = 'La nueva contraseña debe tener al menos 6 caracteres'
        return
      }

      if (this.form.password_nueva !== this.form.password_confirmar) {
        this.error = 'Las contraseñas no coinciden'
        return
      }

      this.loading = true

      try {
        const response = await fetch(`${API_URL}/change-password`, {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
            'Authorization': `Bearer ${localStorage.getItem('token')}`,
          },
          body: JSON.stringify({
            id: this.usuarioId,
            password_actual: this.form.password_actual,
            password_nueva: this.form.password_nueva,
          }),
        })

        if (!response.ok) {
          const errorData = await response.json()
          throw new Error(errorData.detail || 'Error al cambiar la contraseña')
        }

        this.success = 'Contraseña cambiad exitosamente'
        setTimeout(() => {
          this.closeModal()
        }, 1500)
      } catch (err) {
        this.error = err.message || 'Error al cambiar la contraseña'
      } finally {
        this.loading = false
      }
    },

    closeModal() {
      this.form = {
        password_actual: '',
        password_nueva: '',
        password_confirmar: '',
      }
      this.error = null
      this.success = null
      this.showCurrentPassword = false
      this.showNewPassword = false
      this.showConfirmPassword = false
      this.$emit('close')
    },
  },
})
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  justify-content: center;
  align-items: center;
  z-index: 1000;
}

.modal-content {
  background: white;
  border-radius: 8px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.3);
  width: 100%;
  max-width: 450px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 20px;
  border-bottom: 1px solid #eee;
}

.modal-header h2 {
  margin: 0;
  color: #667eea;
  font-size: 20px;
}

.close-btn {
  background: none;
  border: none;
  font-size: 24px;
  cursor: pointer;
  color: #999;
  padding: 0;
  transition: color 0.2s;
}

.close-btn:hover {
  color: #333;
}

.change-password-form {
  padding: 20px;
}

.form-group {
  margin-bottom: 20px;
}

label {
  display: block;
  margin-bottom: 8px;
  color: #333;
  font-weight: bold;
  font-size: 14px;
}

.password-input-group {
  display: flex;
  align-items: center;
  position: relative;
}

input {
  width: 100%;
  padding: 12px;
  padding-right: 40px;
  border: 1px solid #ddd;
  border-radius: 4px;
  font-size: 14px;
  box-sizing: border-box;
  transition: border-color 0.3s;
}

input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 5px rgba(102, 126, 234, 0.3);
}

.toggle-password {
  position: absolute;
  right: 12px;
  background: none;
  border: none;
  cursor: pointer;
  font-size: 18px;
  padding: 4px 8px;
  transition: opacity 0.2s;
}

.toggle-password:hover {
  opacity: 0.7;
}

.error-message {
  color: #d32f2f;
  background: #ffebee;
  padding: 12px;
  border-radius: 4px;
  margin-bottom: 15px;
  font-size: 14px;
  border-left: 4px solid #d32f2f;
}

.success-message {
  color: #388e3c;
  background: #e8f5e9;
  padding: 12px;
  border-radius: 4px;
  margin-bottom: 15px;
  font-size: 14px;
  border-left: 4px solid #388e3c;
}

.form-actions {
  display: flex;
  gap: 10px;
  margin-top: 20px;
}

.btn-cancel {
  flex: 1;
  padding: 10px;
  background: #f5f5f5;
  color: #333;
  border: 1px solid #ddd;
  border-radius: 4px;
  cursor: pointer;
  font-weight: bold;
  transition: background 0.2s;
}

.btn-cancel:hover {
  background: #efefef;
}

.btn-submit {
  flex: 1;
  padding: 10px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
  font-weight: bold;
  transition: transform 0.2s;
}

.btn-submit:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
}

.btn-submit:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}
</style>

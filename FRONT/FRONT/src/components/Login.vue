<template>
  <div class="login-container">
    <div class="login-box">
      <h1>Sistema de Gestión de Biblioteca</h1>
      <h2>Iniciar Sesión</h2>
      
      <form @submit.prevent="handleLogin">
        <div class="form-group">
          <label for="usuario">Usuario:</label>
          <input
            id="usuario"
            v-model="loginForm.usuario"
            type="text"
            placeholder="Ingresa tu usuario"
            required
          />
        </div>

        <div class="form-group">
          <label for="password">Contraseña:</label>
          <div class="password-input-group">
            <input
              id="password"
              v-model="loginForm.password"
              :type="showLoginPassword ? 'text' : 'password'"
              placeholder="Ingresa tu contraseña"
              required
            />
            <button
              type="button"
              @click="showLoginPassword = !showLoginPassword"
              class="toggle-password"
              :title="showLoginPassword ? 'Ocultar contraseña' : 'Mostrar contraseña'"
            >
              {{ showLoginPassword ? '👁️' : '👁️‍🗨️' }}
            </button>
          </div>
        </div>

        <button type="submit" :disabled="loading" class="btn-login">
          {{ loading ? 'Iniciando sesión...' : 'Iniciar Sesión' }}
        </button>
      </form>

      <div v-if="error" class="error-message">
        {{ error }}
      </div>

      <p class="signup-link">
        ¿No tienes cuenta? 
        <button type="button" @click="showSignup = !showSignup" class="link-button">
          {{ showSignup ? 'Volver al login' : 'Crear una cuenta' }}
        </button>
      </p>

      <div v-if="showSignup" class="signup-form">
        <h3>Crear Nueva Cuenta</h3>
        <form @submit.prevent="handleSignup">
          <div class="form-group">
            <label for="new-usuario">Usuario:</label>
            <input
              id="new-usuario"
              v-model="signupForm.usuario"
              type="text"
              placeholder="Elige un usuario"
              required
            />
          </div>

          <div class="form-group">
            <label for="new-email">Email:</label>
            <input
              id="new-email"
              v-model="signupForm.email"
              type="email"
              placeholder="Tu email"
              required
            />
          </div>

          <div class="form-group">
            <label for="new-password">Contraseña:</label>
            <div class="password-input-group">
              <input
                id="new-password"
                v-model="signupForm.password"
                :type="showSignupPassword ? 'text' : 'password'"
                placeholder="Crea una contraseña"
                required
              />
              <button
                type="button"
                @click="showSignupPassword = !showSignupPassword"
                class="toggle-password"
                :title="showSignupPassword ? 'Ocultar contraseña' : 'Mostrar contraseña'"
              >
                {{ showSignupPassword ? '👁️' : '👁️‍🗨️' }}
              </button>
            </div>
          </div>

          <button type="submit" :disabled="loading" class="btn-login">
            {{ loading ? 'Creando cuenta...' : 'Crear Cuenta' }}
          </button>
        </form>

        <div v-if="signupError" class="error-message">
          {{ signupError }}
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { defineComponent } from 'vue';
import { supabase } from '../supabase';

export default defineComponent({
  name: 'Login',
  data() {
    return {
      loginForm: {
        usuario: '',
        password: '',
      },
      signupForm: {
        usuario: '',
        email: '',
        password: '',
      },
      loading: false,
      error: null,
      signupError: null,
      showSignup: false,
      showLoginPassword: false,
      showSignupPassword: false,
    };
  },
  methods: {
    async handleLogin() {
      this.loading = true;
      this.error = null;

      try {
        const { data, error } = await supabase.auth.signInWithPassword({
          email: this.loginForm.usuario, // Cambia "usuario" por "email" si es necesario
          password: this.loginForm.password,
        });

        if (error) {
          throw new Error(error.message);
        }

        // Guardar el token en localStorage
        localStorage.setItem('token', data.session.access_token);
        localStorage.setItem('usuario', JSON.stringify(data.user));

        // Redirigir al dashboard
        this.$router.push('/dashboard');
      } catch (err) {
        this.error = err.message;
      } finally {
        this.loading = false;
      }
    },

    async handleSignup() {
      this.loading = true;
      this.signupError = null;

      try {
        const { data, error } = await supabase.auth.signUp({
          email: this.signupForm.email,
          password: this.signupForm.password,
        }, {
          data: {
            usuario: this.signupForm.usuario,
            rol: 'usuario',
            estado: 1,
          },
        });

        if (error) {
          throw new Error(error.message);
        }

        // Limpieza y mensaje
        alert('Cuenta creada exitosamente. Ahora puedes iniciar sesión.');
        this.showSignup = false;
        this.signupForm = { usuario: '', email: '', password: '' };
      } catch (err) {
        this.signupError = err.message || 'Error al crear cuenta';
      } finally {
        this.loading = false;
      }
    },
  },
});
</script>

<style scoped>
.login-container {
  display: flex;
  justify-content: center;
  align-items: center;
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  font-family: Arial, sans-serif;
}

.login-box {
  background: white;
  padding: 40px;
  border-radius: 8px;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.2);
  width: 100%;
  max-width: 420px;
}

h1 {
  color: #333;
  text-align: center;
  margin-bottom: 10px;
  font-size: 24px;
}

h2 {
  color: #667eea;
  text-align: center;
  margin-bottom: 30px;
  font-size: 20px;
}

h3 {
  color: #667eea;
  margin-bottom: 20px;
  font-size: 18px;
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

input {
  width: 100%;
  padding: 12px;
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

.password-input-group {
  display: flex;
  align-items: center;
  position: relative;
}

.password-input-group input {
  flex: 1;
  padding-right: 40px;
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

.btn-login {
  width: 100%;
  padding: 12px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  border-radius: 4px;
  font-size: 16px;
  font-weight: bold;
  cursor: pointer;
  transition: transform 0.2s;
}

.btn-login:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
}

.btn-login:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.error-message {
  color: #d32f2f;
  background: #ffebee;
  padding: 12px;
  border-radius: 4px;
  margin-top: 15px;
  font-size: 14px;
  border-left: 4px solid #d32f2f;
}

.signup-link {
  text-align: center;
  margin-top: 20px;
  color: #666;
  font-size: 14px;
}

.link-button {
  background: none;
  border: none;
  color: #667eea;
  cursor: pointer;
  text-decoration: underline;
  font-weight: bold;
  padding: 0;
}

.link-button:hover {
  color: #764ba2;
}

.signup-form {
  margin-top: 30px;
  padding-top: 30px;
  border-top: 1px solid #eee;
}
</style>

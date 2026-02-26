<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import ChangePasswordModal from './components/ChangePasswordModal.vue'

const router = useRouter()
const usuario = ref(null)
const token = ref(null)
const showChangePasswordModal = ref(false)

onMounted(() => {
  token.value = localStorage.getItem('token')
  const usuarioStr = localStorage.getItem('usuario')
  if (usuarioStr) {
    usuario.value = JSON.parse(usuarioStr)
  }
})

const handleLogout = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('usuario')
  usuario.value = null
  token.value = null
  router.push('/login')
}

const isAuthenticated = computed(() => !!token.value)
const currentRoute = computed(() => router.currentRoute.value.name)

const hasRole = (roles) => {
  if (!usuario.value) return false
  return roles.includes(usuario.value.rol)
}

const navigateTo = (routeName) => {
  router.push({
    name: routeName,
  })
}
</script>

<template>
  <div class="app-container">
    <!-- Navbar solo visible si está autenticado -->
    <nav v-if="isAuthenticated" class="navbar">
      <div class="nav-brand">📚 Biblioteca</div>
      <div class="nav-tabs">
        <!-- Dashboard: solo admin -->
        <button
          v-if="hasRole(['admin'])"
          :class="{ active: currentRoute === 'Dashboard' }"
          @click="navigateTo('Dashboard')"
          class="tab-button"
          title="Solo para administradores"
        >
          Dashboard Admin
        </button>

        <!-- Dashboard Moderador: solo moderador -->
        <button
          v-if="hasRole(['moderador'])"
          :class="{ active: currentRoute === 'DashboardModerador' }"
          @click="navigateTo('DashboardModerador')"
          class="tab-button"
        >
          Dashboard Moderador
        </button>

        <!-- Autores: solo admin -->
        <button
          v-if="hasRole(['admin'])"
          :class="{ active: currentRoute === 'Autores' }"
          @click="navigateTo('Autores')"
          class="tab-button"
          title="Solo para administradores"
        >
          Autores
        </button>

        <!-- Libros: admin y moderador -->
        <button
          v-if="hasRole(['admin', 'moderador'])"
          :class="{ active: currentRoute === 'Libros' }"
          @click="navigateTo('Libros')"
          class="tab-button"
        >
          Libros
        </button>

        <!-- Estudiantes: admin y moderador -->
        <button
          v-if="hasRole(['admin', 'moderador'])"
          :class="{ active: currentRoute === 'Estudiantes' }"
          @click="navigateTo('Estudiantes')"
          class="tab-button"
        >
          Estudiantes
        </button>

        <!-- Préstamos: admin y moderador -->
        <button
          v-if="hasRole(['admin', 'moderador'])"
          :class="{ active: currentRoute === 'Préstamos' }"
          @click="navigateTo('Préstamos')"
          class="tab-button"
        >
          Préstamos
        </button>

        <!-- Usuarios: solo admin -->
        <button
          v-if="hasRole(['admin'])"
          :class="{ active: currentRoute === 'Usuarios' }"
          @click="navigateTo('Usuarios')"
          class="tab-button"
          title="Solo para administradores"
        >
          Usuarios
        </button>
      </div>

      <div class="nav-user">
        <span class="user-name" v-if="usuario">
          {{ usuario.usuario }}
          <span class="user-role">({{ usuario.rol }})</span>
        </span>
        <button @click="showChangePasswordModal = true" class="btn-change-password">Cambiar contraseña</button>
        <button @click="handleLogout" class="btn-logout">Cerrar sesión</button>
      </div>
    </nav>

    <main class="main-content">
      <router-view />
    </main>

    <!-- Modal de cambiar contraseña -->
    <ChangePasswordModal
      :isOpen="showChangePasswordModal"
      :usuarioId="usuario?.id || 0"
      @close="showChangePasswordModal = false"
    />
  </div>
</template>

<style scoped>
.app-container {
  min-height: 100vh;
  background: var(--app-bg);
  color: var(--text-main);
}

.navbar {
  background: linear-gradient(120deg, #0b1f3a, #123a68);
  color: white;
  padding: 0;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.nav-brand {
  font-size: 1.5em;
  font-weight: bold;
  padding: 15px 30px;
  letter-spacing: 1px;
  white-space: nowrap;
}

.nav-tabs {
  display: flex;
  gap: 0;
  flex: 1;
}

.tab-button {
  background-color: transparent;
  color: white;
  border: none;
  padding: 15px 25px;
  font-size: 1em;
  cursor: pointer;
  transition: all 0.3s ease;
  border-bottom: 3px solid transparent;
  white-space: nowrap;
}

.tab-button:hover {
  background-color: rgba(255, 255, 255, 0.1);
}

.tab-button.active {
  border-bottom-color: #4da3ff;
  background-color: rgba(77, 163, 255, 0.18);
  font-weight: bold;
}

.nav-user {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 0 30px;
}

.user-name {
  color: #4da3ff;
  font-weight: bold;
}

.user-role {
  color: #888;
  font-size: 0.85em;
  margin-left: 5px;
}

.btn-logout {
  background: linear-gradient(135deg, #ff6b6b, #ee5a6f);
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: bold;
  transition: transform 0.2s;
  white-space: nowrap;
}

.btn-logout:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(255, 107, 107, 0.4);
}

.btn-change-password {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  border: none;
  padding: 8px 16px;
  border-radius: 4px;
  cursor: pointer;
  font-weight: bold;
  transition: transform 0.2s;
  white-space: nowrap;
}

.btn-change-password:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 15px rgba(102, 126, 234, 0.4);
}

.main-content {
  padding: 20px 0;
}

@media (max-width: 768px) {
  .navbar {
    flex-wrap: wrap;
  }

  .nav-brand {
    padding: 15px 20px;
    width: 100%;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
    order: 1;
  }

  .nav-tabs {
    width: 100%;
    flex-wrap: wrap;
    order: 3;
  }

  .nav-user {
    width: 100%;
    padding: 15px 20px;
    order: 2;
    border-bottom: 1px solid rgba(255, 255, 255, 0.1);
  }

  .tab-button {
    flex: 1;
    text-align: center;
    padding: 12px 15px;
    min-width: 100px;
    font-size: 0.9em;
  }
}

.logo {
  height: 6em;
  padding: 1.5em;
  will-change: filter;
  transition: filter 300ms;
}

.logo:hover {
  filter: drop-shadow(0 0 2em #646cffaa);
}

.logo.vue:hover {
  filter: drop-shadow(0 0 2em #42b883aa);
}
</style>

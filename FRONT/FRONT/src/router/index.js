import { createRouter, createWebHistory } from 'vue-router'
import Login from '../components/Login.vue'
import Dashboard from '../components/Dashboard.vue'
import DashboardModerador from '../components/DashboardModerador.vue'
import AutoresCRUD from '../components/AutoresCRUD.vue'
import LibrosCRUD from '../components/LibrosCRUD.vue'
import EstudiantesCRUD from '../components/EstudiantesCRUD.vue'
import PrestamosCRUD from '../components/PrestamosCRUD.vue'
import UsuariosCRUD from '../components/UsuariosCRUD.vue'

const routes = [
  {
    path: '/login',
    name: 'Login',
    component: Login,
  },
  {
    path: '/dashboard',
    name: 'Dashboard',
    component: Dashboard,
    meta: { requiresAuth: true, roles: ['admin'] },
  },
  {
    path: '/dashboard-moderador',
    name: 'DashboardModerador',
    component: DashboardModerador,
    meta: { requiresAuth: true, roles: ['moderador'] },
  },
  {
    path: '/autores',
    name: 'Autores',
    component: AutoresCRUD,
    meta: { requiresAuth: true, roles: ['admin'] },
  },
  {
    path: '/libros',
    name: 'Libros',
    component: LibrosCRUD,
    meta: { requiresAuth: true, roles: ['admin', 'moderador'] },
  },
  {
    path: '/estudiantes',
    name: 'Estudiantes',
    component: EstudiantesCRUD,
    meta: { requiresAuth: true, roles: ['admin', 'moderador'] },
  },
  {
    path: '/prestamos',
    name: 'Préstamos',
    component: PrestamosCRUD,
    meta: { requiresAuth: true, roles: ['admin', 'moderador'] },
  },
  {
    path: '/usuarios',
    name: 'Usuarios',
    component: UsuariosCRUD,
    meta: { requiresAuth: true, roles: ['admin'] },
  },
  {
    path: '/',
    redirect: (to) => {
      const usuarioStr = localStorage.getItem('usuario')
      const token = localStorage.getItem('token')
      
      if (!token || !usuarioStr) {
        return '/login'
      }

      const usuario = usuarioStr ? JSON.parse(usuarioStr) : null
      
      if (usuario?.rol === 'moderador') {
        return '/dashboard-moderador'
      }
      return '/dashboard'
    },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// Guard de autenticación y autorización
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const usuarioStr = localStorage.getItem('usuario')
  const usuario = usuarioStr ? JSON.parse(usuarioStr) : null
  
  if (to.meta.requiresAuth && !token) {
    // Si la ruta requiere autenticación y no hay token, ir a login
    next('/login')
  } else if (to.path === '/login' && token) {
    // Si ya está autenticado e intenta ir a login, redirigir según su rol
    if (usuario?.rol === 'moderador') {
      next('/dashboard-moderador')
    } else {
      next('/dashboard')
    }
  } else if (to.meta.roles && to.meta.roles.length > 0) {
    // Si la ruta tiene restricción de roles
    if (!usuario || !to.meta.roles.includes(usuario.rol)) {
      // Redirección inteligente: si intenta entrar a una zona prohibida, lo enviamos a su dashboard
      if (usuario?.rol === 'moderador') {
        next('/dashboard-moderador')
      } else {
        next('/dashboard')
      }
    } else {
      next()
    }
  } else {
    next()
  }
})

export default router

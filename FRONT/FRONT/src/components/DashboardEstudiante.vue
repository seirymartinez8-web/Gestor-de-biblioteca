<template>
  <div class="dashboard">
    <header class="header">
      <div class="header-left">
        <img src="/logo.png" alt="Logo" class="logo" />
        <h1>Biblioteca Universitaria</h1>
      </div>
      <div class="header-right">
        <nav>
          <ul>
            <li><a href="#">Inicio</a></li>
            <li><a href="#">Libros Disponibles</a></li>
            <li><a href="#">Mis Préstamos</a></li>
            <li><a href="#">Mi Perfil</a></li>
          </ul>
        </nav>
      </div>
    </header>

    <main class="main-content">
      <section class="metrics">
        <div class="card">
          <h3>Libros Disponibles</h3>
          <p>2</p>
        </div>
        <div class="card">
          <h3>Mis Préstamos Activos</h3>
          <p>3</p>
        </div>
        <div class="card">
          <h3>Días para Devolver</h3>
          <p>5</p>
        </div>
      </section>

      <section class="available-books">
        <h3>Libros Disponibles</h3>
        <div class="book-cards">
          <div class="book-card">
            <img src="/book1.jpg" alt="Portada del libro" class="book-cover" />
            <h4>Título del Libro 1</h4>
            <p>Autor: Autor 1</p>
            <button>Solicitar Préstamo</button>
          </div>
          <div class="book-card">
            <img src="/book2.jpg" alt="Portada del libro" class="book-cover" />
            <h4>Título del Libro 2</h4>
            <p>Autor: Autor 2</p>
            <button>Solicitar Préstamo</button>
          </div>
        </div>
      </section>

      <section class="my-loans">
        <h3>Mis Préstamos</h3>
        <table>
          <thead>
            <tr>
              <th>Libro</th>
              <th>Fecha de Préstamo</th>
              <th>Fecha de Devolución</th>
              <th>Estado</th>
              <th>Acciones</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <td>Libro A</td>
              <td>2026-02-15</td>
              <td>2026-02-25</td>
              <td>Activo</td>
              <td><button>Ver Detalles</button></td>
            </tr>
            <tr>
              <td>Libro B</td>
              <td>2026-02-10</td>
              <td>2026-02-20</td>
              <td>Devuelto</td>
              <td><button>Ver Detalles</button></td>
            </tr>
          </tbody>
        </table>
      </section>
    </main>
  </div>
</template>

<script>
export default {
  name: "DashboardEstudiante",
};
</script>

<style scoped>
.dashboard {
  display: flex;
  flex-direction: column;
  font-family: Arial, sans-serif;
  height: 100vh;
}

.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  background-color: #2c3e50;
  color: #ecf0f1;
  padding: 10px 20px;
}

.header-left {
  display: flex;
  align-items: center;
}

.header-left .logo {
  height: 50px;
  margin-right: 10px;
}

.header-right nav ul {
  display: flex;
  list-style: none;
  gap: 20px;
  padding: 0;
}

.header-right nav ul li a {
  color: #ecf0f1;
  text-decoration: none;
  font-weight: bold;
}

.main-content {
  flex: 1;
  padding: 20px;
  background-color: #f8f9fa;
}

.metrics {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
}

.card {
  background-color: #ffffff;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 15px;
  flex: 1;
  text-align: center;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.available-books {
  margin-bottom: 20px;
}

.book-cards {
  display: flex;
  gap: 20px;
}

.book-card {
  background-color: #ffffff;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 15px;
  text-align: center;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
  flex: 1;
}

.book-card .book-cover {
  width: 100%;
  height: auto;
  border-radius: 5px;
  margin-bottom: 10px;
}

.my-loans table {
  width: 100%;
  border-collapse: collapse;
}

.my-loans th, .my-loans td {
  border: 1px solid #ddd;
  padding: 8px;
  text-align: left;
}

.my-loans th {
  background-color: #f4f4f4;
}

.my-loans button {
  background-color: #27ae60;
  color: #fff;
  border: none;
  padding: 5px 10px;
  border-radius: 5px;
  cursor: pointer;
}

.my-loans button:hover {
  background-color: #219150;
}
</style>
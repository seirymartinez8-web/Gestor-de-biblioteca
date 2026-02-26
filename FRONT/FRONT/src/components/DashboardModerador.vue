<template>
  <div class="dashboard">
    <header class="header">
      <div class="header-left">
        <img src="/logo.png" alt="Logo" class="logo" />
        <h1>Sistema Universitario</h1>
      </div>
      <div class="header-right">
        <input type="text" placeholder="Buscar..." class="search-bar" />
        <i class="icon-notifications"></i>
        <div class="profile">
          <img src="/profile.jpg" alt="Perfil" class="profile-pic" />
        </div>
      </div>
    </header>

    <div class="content-wrapper">
      <aside class="sidebar">
        <nav>
          <ul>
            <li><a href="#">Dashboard</a></li>
            <li><a href="#">Libros</a></li>
            <li><a href="#">Estudiantes</a></li>
            <li><a href="#">Préstamos</a></li>
          </ul>
        </nav>
      </aside>

      <main class="main-content">
        <section class="metrics">
          <div class="card">
            <h3>Libros</h3>
            <p>1,234</p>
          </div>
          <div class="card">
            <h3>Estudiantes</h3>
            <p>567</p>
          </div>
          <div class="card">
            <h3>Préstamos</h3>
            <p>89</p>
          </div>
          <div class="card">
            <h3>Devoluciones</h3>
            <p>45</p>
          </div>
        </section>

        <section class="charts">
          <div class="chart">
            <h3>Préstamos por Mes</h3>
            <canvas id="loansChart"></canvas>
          </div>
          <div class="chart">
            <h3>Categorías Más Prestadas</h3>
            <canvas id="categoriesChart"></canvas>
          </div>
        </section>

        <section class="table-section">
          <h3>Estudiantes con Retrasos</h3>
          <table>
            <thead>
              <tr>
                <th>ID</th>
                <th>Nombre</th>
                <th>Días de Retraso</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td>1</td>
                <td>Juan Pérez</td>
                <td>5</td>
              </tr>
              <tr>
                <td>2</td>
                <td>María López</td>
                <td>3</td>
              </tr>
            </tbody>
          </table>
        </section>
      </main>
    </div>
  </div>
</template>

<script>
export default {
  name: "DashboardModerador",
  mounted() {
    // Inicializar gráficos con Chart.js
  },
};
</script>

<style scoped>
.dashboard {
  display: flex;
  flex-direction: column;
  height: 100vh;
  font-family: Arial, sans-serif;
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
  height: 60px;
  margin-right: 10px;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 15px;
}

.search-bar {
  padding: 5px;
  border-radius: 5px;
  border: 1px solid #ddd;
}

.profile-pic {
  height: 40px;
  width: 40px;
  border-radius: 50%;
}

.content-wrapper {
  display: flex;
  flex: 1;
}

.sidebar {
  width: 200px;
  background-color: #34495e;
  color: #ecf0f1;
  padding: 20px;
}

.sidebar nav ul {
  list-style: none;
  padding: 0;
}

.sidebar nav ul li {
  margin: 15px 0;
}

.sidebar nav ul li a {
  color: #ecf0f1;
  text-decoration: none;
}

.main-content {
  flex: 1;
  background-color: #f8f9fa;
  padding: 20px;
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

.charts {
  display: flex;
  gap: 20px;
  margin-bottom: 20px;
}

.chart {
  background-color: #ffffff;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 15px;
  flex: 1;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.table-section {
  background-color: #ffffff;
  border: 1px solid #ddd;
  border-radius: 8px;
  padding: 15px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.table-section table {
  width: 100%;
  border-collapse: collapse;
}

.table-section th, .table-section td {
  border: 1px solid #ddd;
  padding: 8px;
  text-align: left;
}

.table-section th {
  background-color: #f4f4f4;
}
</style>

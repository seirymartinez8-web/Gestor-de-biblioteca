const express = require('express');
const cors = require('cors');

const app = express();

// Configurar CORS para permitir solicitudes desde http://localhost:5173
app.use(cors({
  origin: 'http://localhost:5173',
  methods: ['GET', 'POST', 'PUT', 'DELETE'],
  credentials: true,
}));

// Middleware para parsear JSON
app.use(express.json());

// Ruta de ejemplo para login
app.post('/login', (req, res) => {
  res.json({ message: 'Login exitoso' });
});

// Ruta de ejemplo para libros
app.get('/libros', (req, res) => {
  res.json({ message: 'Libros disponibles' });
});

// Iniciar el servidor
const PORT = 8000;
app.listen(PORT, () => {
  console.log(`Servidor corriendo en http://localhost:${PORT}`);
});
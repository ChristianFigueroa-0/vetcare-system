const express = require('express');
const jwt = require('jsonwebtoken');
const app = express();
const PORT = 3001;

app.use(express.json());

const JWT_SECRET = process.env.JWT_SECRET || 'mi_super_secreto_seguro_y_largo_debe_estar_en_env';

function authenticateToken(req, res, next) {
    const authHeader = req.headers['authorization'];
    const token = authHeader && authHeader.split(' ')[1];

    if (token == null) return res.sendStatus(401);

    jwt.verify(token, JWT_SECRET, (err, user) => {
        if (err) return res.sendStatus(403);
        req.user = user;
        next();
    });
}

app.get('/health', (req, res) => {
  res.status(200).json({ status: 'OK', service: 'VetCare Pets (Patients) Service' });
});

// Lista de mascotas registradas (protegida con JWT)
app.get('/', authenticateToken, (req, res) => {
    res.json([
        { id: 1, pet_name: "Firulais", species: "Perro", breed: "Golden Retriever", owner: "Carlos López" },
        { id: 2, pet_name: "Michi", species: "Gato", breed: "Siamés", owner: "Ana García" }
    ]);
});

app.listen(PORT, () => {
  console.log(`VetCare Pets Service listening on port ${PORT}`);
});

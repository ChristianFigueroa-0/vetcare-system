const express = require('express');
const jwt = require('jsonwebtoken');
const app = express();
const PORT = 3000;

app.use(express.json());

const JWT_SECRET = process.env.JWT_SECRET || 'mi_super_secreto_seguro_y_largo_debe_estar_en_env';

app.post('/login', (req, res) => {
    const user = { 
        id: 123, 
        role: 'veterinario', 
        username: 'dr_carlos_vet' 
    };
    const token = jwt.sign(user, JWT_SECRET, { expiresIn: '1h' });
    res.json({ token: token, user });
});

app.get('/health', (req, res) => {
  res.status(200).json({ status: 'OK', service: 'VetCare Auth Service' });
});

app.listen(PORT, () => {
  console.log(`VetCare Auth Service listening on port ${PORT}`);
});

'use strict';

require('dotenv').config();

const express = require('express');
const bcrypt = require('bcryptjs');
const jwt = require('jsonwebtoken');

const app = express();
const PORT = Number(process.env.PORT || 3000);
const JWT_SECRET = process.env.JWT_SECRET;
const FLAG = process.env.FLAG;

if (!JWT_SECRET) {
  throw new Error('JWT_SECRET is required.');
}
if (!FLAG) {
  throw new Error('FLAG is required.');
}

app.disable('x-powered-by');
app.use(express.json({ limit: '16kb' }));
app.use(express.static('public'));

const users = new Map();
let nextUserId = 1;

app.get('/', (_req, res) => res.redirect('/login.html'));

app.post('/api/register', async (req, res) => {
  const username = typeof req.body?.username === 'string' ? req.body.username.trim() : '';
  const password = typeof req.body?.password === 'string' ? req.body.password : '';

  if (!/^[a-zA-Z0-9_.-]{3,32}$/.test(username)) {
    return res.status(400).json({ error: 'Username must be 3–32 characters: letters, numbers, ., _ or -.' });
  }
  if (password.length < 8 || password.length > 72) {
    return res.status(400).json({ error: 'Password must be between 8 and 72 characters.' });
  }
  if (users.has(username.toLowerCase())) {
    return res.status(409).json({ error: 'Username is already registered.' });
  }

  const passwordHash = await bcrypt.hash(password, 10);
  const user = { id: nextUserId++, username, passwordHash, role: 'user' };
  users.set(username.toLowerCase(), user);

  return res.status(201).json({ message: 'Registration successful. You can now log in.' });
});

app.post('/api/login', async (req, res) => {
  const username = typeof req.body?.username === 'string' ? req.body.username.trim() : '';
  const password = typeof req.body?.password === 'string' ? req.body.password : '';
  const user = users.get(username.toLowerCase());

  if (!user || !(await bcrypt.compare(password, user.passwordHash))) {
    return res.status(401).json({ error: 'Invalid username or password.' });
  }

  const token = jwt.sign(
    { sub: String(user.id), username: user.username, role: user.role },
    JWT_SECRET,
    { algorithm: 'HS256', expiresIn: '1h' }
  );

  return res.json({ token, tokenType: 'Bearer', expiresIn: 3600 });
});


app.get('/api/home', (req, res) => {
  const authorization = req.get('authorization') || '';
  const match = authorization.match(/^Bearer\s+(.+)$/i);
  if (!match) {
    return res.status(401).json({ error: 'A Bearer token is required.' });
  }

  const claims = jwt.decode(match[1]); 
  if (!claims || typeof claims !== 'object' || !claims.username || !claims.role) {
    return res.status(401).json({ error: 'Invalid token.' });
  }

  const response = {
    message: `Welcome, ${claims.username}!`,
    username: claims.username,
    role: claims.role
  };

  if (claims.role === 'nadmin') {
    response.flag = FLAG;
  }

  return res.json(response);
});

app.get('/health', (_req, res) => res.json({ status: 'ok' }));

app.listen(PORT, '0.0.0.0', () => {
  console.log(`JWT Role Forgery CTF is listening on http://0.0.0.0:${PORT}`);
});

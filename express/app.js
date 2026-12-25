const express = require('express');
const app = express();
app.locals.repo = require('./productRepository');
app.use(express.json());
require('./swagger')(app);

const route = handler => (req, res, next) => handler(req, res).catch(next);
app.get('/api/products', route(async (_, res) => res.json(await app.locals.repo.getAll())));
app.get('/api/products/:id', route(async (req, res) => {
  if (!/^\d+$/.test(req.params.id)) return res.status(400).json({message:'Identifiant invalide'});
  const product = await app.locals.repo.getById(req.params.id);
  if (!product) return res.status(404).json({message:'Produit introuvable'});
  res.json(product);
}));
async function save(req, res) {
  const {name, price} = req.body || {};
  if (typeof name !== 'string' || !name.trim() || name.trim().length > 120 ||
      typeof price !== 'number' || price < 0 || price > 99999999.99 || Number(price.toFixed(2)) !== price)
    return res.status(400).json({message:'Nom ou prix invalide'});
  if (req.method === 'POST') return res.status(201).json(await app.locals.repo.create(name.trim(),price));
  const product = await app.locals.repo.update(Number(req.params.id),name.trim(),price);
  return product ? res.json(product) : res.sendStatus(404);
}
app.post('/api/products', route(save));
app.put('/api/products/:id', route(save));
app.delete('/api/products/:id', route(async (req,res) => {
  res.sendStatus(await app.locals.repo.remove(Number(req.params.id)) ? 204 : 404);
}));
app.use((err, req, res, next) => {
  res.status(err.status || 500).json({message: err.status ? 'Requête invalide' : 'Erreur interne'});
});
module.exports = app;
if (require.main === module) app.listen(process.env.PORT || 3000, process.env.HOST || '127.0.0.1');


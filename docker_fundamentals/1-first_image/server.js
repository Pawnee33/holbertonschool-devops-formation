import express from "express";

const app = express();
const port = 3000;
const name = process.env.NAME || "World";

app.get('/', (req, res) => {
  res.send(`Hello ${name}, it doesn't only work on my machine!`);
});

app.listen(port, () => {
  console.log(`Example app listening on port ${port}`);
});

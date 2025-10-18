// server.js
import express from "express";
import cors from "cors"

const app = express();


app.use(express.json());
app.use(cors())


let dataStore = { message: "Hello from Node.js Express" };

app.get("/data", (req, res) => {
  res.json(dataStore);
});

app.post("/data", (req, res) => {
  dataStore = { ...dataStore, ...req.body };
  console.log("Received data in JS server:", req.body);
  res.json({ status: "success", received: req.body });
});

const PORT = 3000;
app.listen(PORT, () => console.log(`JS server running at http://127.0.0.1:${PORT}`));

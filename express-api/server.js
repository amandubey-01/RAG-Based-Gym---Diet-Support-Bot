import express from "express";
import axios from "axios";

const app = express();
app.use(express.json());

app.post("/ask", async (req, res) => {
  try {
    const { question } = req.body;

    const response = await axios.post(
      "http://127.0.0.1:8000/answer",
      { question }
    );

    res.json(response.data);
  } catch (err) {
    console.error(err.message);
    res.status(500).json({ error: "Something went wrong" });
  }
});

app.listen(3000, () => {
  console.log("Express API running on http://localhost:3000");
});

const express = require("express");
const app = express();
const askGemini = require("../Gemini/Gemini");

app.listen(3000, async () => {
  console.log("Starting...");

  console.log(await askGemini("What is AI?"));
  console.log(await askGemini("Explain it in one simple sentence."));
  console.log(await askGemini("Give a real-life example"));

  console.log("Connected");
});

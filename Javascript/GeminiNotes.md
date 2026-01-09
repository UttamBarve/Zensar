1️⃣ Create Project & Install Dependencies
create Gemini.js
npm init -y
npm install @google/genai dotenv

2️⃣ Create .env File (IMPORTANT)
📁 Inside the same folder as your JS file
GEMINI_API_KEY=AIzaSyABzDFIn_LBsVVL_ytG6k-NzKrgbvaW3OE

3. setup express application:
            const express = require("express");
            const app = express();
            const main = require("../Gemini/Gemini")


            app.listen(3000, async() => {
                console.log("Starting... ")
                await main();
                console.log("Connected");
            });


4️⃣ Create Gemini.js (Final Working Code)
            const { GoogleGenAI } = require("@google/genai");
            const dotenv = require("dotenv");

            dotenv.config();

            const ai = new GoogleGenAI({
            apiKey: process.env.GEMINI_API_KEY,
            });

            // 🔹 Instruction (system-style rules)
            const INSTRUCTION = `
            You are an AI assistant for students.
            Always reply in the following structure:

            1. Definition (1 line)
            2. Explanation (2–3 simple lines)
            3. Real-life example

            Keep language simple and exam-friendly.
            `;

            // 🔹 One example conversation (FEW-SHOT)
            const EXAMPLE_HISTORY = [
            {
                role: "user",
                parts: [{ text: "What is AI?" }],
            },
            {
                role: "model",
                parts: [
                {
                    text: `1. Definition:
            AI is the ability of machines to mimic human intelligence.

            2. Explanation:
            AI uses data and algorithms to learn patterns.
            It improves its performance over time.

            3. Real-life example:
            Voice assistants like Google Assistant.`,
                },
                ],
            },
            ];

            async function main(userMessage) {
            const response = await ai.models.generateContent({
                model: "gemini-2.5-flash",
                contents: [
                // instruction
                {
                    role: "user",
                    parts: [{ text: INSTRUCTION }],
                },

                // example Q&A
                ...EXAMPLE_HISTORY,

                // real question
                {
                    role: "user",
                    parts: [{ text: userMessage }],
                },
                ],
            });

            return response.text;
            }

            module.exports = main;


5️⃣ Run the Project
run app.js
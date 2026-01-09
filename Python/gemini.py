from google import genai

# Create Gemini client
client = genai.Client(
    api_key="API Key"
)

# 🔹 System Instruction
INSTRUCTION = """
You are an AI assistant for students.
Always reply in this structure:

1. Definition (1 line)
2. Explanation (2–3 simple lines)
3. Real-life example

Keep language simple and exam-friendly.
"""

# 🔹 Few-shot example history
EXAMPLE_HISTORY = [
    {
        "role": "user",
        "parts": [{"text": "What is AI?"}]
    },
    {
        "role": "model",
        "parts": [{
            "text": """1. Definition:
AI is the ability of machines to mimic human intelligence.

2. Explanation:
AI uses data and algorithms to learn patterns.
It improves its performance over time.

3. Real-life example:
Voice assistants like Google Assistant."""
        }]
    }
]

def generate_answer(user_message: str) -> str:
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=[
                {"role": "user", "parts": [{"text": INSTRUCTION}]},
                *EXAMPLE_HISTORY,
                {"role": "user", "parts": [{"text": user_message}]},
            ],
        )

        return response.text

    except Exception as e:
        # 🔹 Handle overload gracefully
        if "503" in str(e):
            return "⚠️ Gemini is currently overloaded. Please try again in a few seconds."

        print("Gemini Error:", e)
        return "❌ Something went wrong while generating the response."


print(generate_answer("tell me about interview"))

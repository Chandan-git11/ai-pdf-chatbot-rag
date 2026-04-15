from groq import Groq
from config import GROQ_API_KEY, MODEL_NAME, SYSTEM_PROMPT, TEMPERATURE

client = Groq(api_key=GROQ_API_KEY)

# ---------------- NORMAL CHAT ---------------- #
def get_ai_response(messages):
    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            *messages
        ],
        model=MODEL_NAME,
        temperature=TEMPERATURE
    )

    return chat_completion.choices[0].message.content


# ---------------- PDF CHAT ---------------- #
def get_pdf_response(query, context):
    
    # 🚨 Safety check (VERY IMPORTANT)
    if not context.strip():
        return "⚠️ I could not find relevant information in the uploaded PDF."

    prompt = f"""
You are an AI assistant that answers questions ONLY using the provided context.

Rules:
- Do NOT use outside knowledge
- If answer is not in context, say: "Answer not found in document"
- Keep answer clear and concise

Context:
{context}

Question:
{query}
"""

    chat_completion = client.chat.completions.create(
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": prompt}
        ],
        model=MODEL_NAME,
        temperature=0.3   # lower = more accurate
    )

    return chat_completion.choices[0].message.content
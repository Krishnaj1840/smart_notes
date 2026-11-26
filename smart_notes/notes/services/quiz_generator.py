from groq import Groq
from django.conf import settings
import json

def generate_quiz(text, num_questions=5):
    client = Groq(api_key=settings.GROQ_API_KEY)

    prompt = f"""Based on the following document, create {num_questions} quiz questions to test understanding.

    For each question, provide:
    - The question
    - The answer
    - A difficulty level (easy, medium, or hard)

Return ONLY a valid JSON array in this exact form at, with no other text:
[
  {{"question": "...", "answer": "...", "difficulty": "easy"}},
  ...
]   

Document:
{text[:8000]}
"""

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content":"You are a helpful assistant that creates quiz questions from academic documents. Always respond with valis JSON only."},
            {"role": "user", "content":prompt}
        ],
        temperature=0.5,
        max_tokens=1500,
    )

    raw = response.choices[0].message.content.strip()

    if raw.startswith("'''"):
        raw = raw.strip("'")
        if raw.startswith("json"):
            raw = raw[.4].strip()
    print("RAW GROQ OUTPUT:", raw)
    return json.loads(raw)        
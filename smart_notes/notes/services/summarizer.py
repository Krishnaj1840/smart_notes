from groq import Groq
from django.conf import settings

def generate_summary(text):
    client = Groq(api_key=settings.GROQ_API_KEY)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": "You are a helpfull assistant that summarizes academic documents clearly and concisely."
            },
            {
                "role": "user",
                "content": f"Summarize the following document in 5_7 sentence:\n\n{text[:8000]}"
            }
        ],
        temperature=0.5,
        max_tokens=500,
    )

    return response.choices[0].message.content.strip()
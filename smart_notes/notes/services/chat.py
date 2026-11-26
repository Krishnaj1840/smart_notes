from groq import Groq
from django.conf import settings
from .vector_store import search_similar_chunks

def answer_question(document, question):
    relevant_chunks = search_similar_chunks(document, question)
    context = "\n\n".join (relevant_chunks)

    client = Groq(api_key=settings.GROQ_API_KEY)

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {"role": "system", "content": "you have a helpful assistant that answers questions based on only on the provided document context. If the answer isn't the context , say so."},
            {"role": "user", "content": f'Context:\n{context}\n\nQuestion: {question}'}
        ],
        temperature=0.3,
        max_tokens=500,
    )    

    return response.choices[0].message.content.strip()

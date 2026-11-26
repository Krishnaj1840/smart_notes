import os
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer
from django.conf import settings

_model = None

def get_model():
    global _model
    if _model is None:
        _model = SentenceTransformer('all-MiniLM-L6-v2')
    return _model

def chunk_test(text, chunk_size=800, overlap=100):
    chunks = []
    start = 0
    while start < len(text):
        end = start + chunk_size
        chunks.append(text[start:end])
        start += chunk_size - overlap
    return chunks

def get_index_path(document_id):
    index_dir = os.path.join(settings.BASE_DIR, 'vector_indexes')
    os.makedirs(index_dir, exist_ok=True) 
    return os.path.join(index_dir, f'doc_{document_id}.index') 

def build_index_for_document(document):
    from ..models import DocumentChunk

    DocumentChunk.objects.filter(document=document).delete()

    chunks = chunk_test(document.extracted_text)
    model = get_model()
    embeddings = model.encode(chunks) 

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings).astype('float32'))

    faiss.write_index(index, get_index_path(document.id))

    for i, chunk in enumerate(chunks):
        DocumentChunk.objects.create(document=document, chunk_index=i, content=chunk)

    return len(chunks)    

def search_similar_chunks(document, query, top_k=3):
    from ..models import DocumentChunk

    index_path = get_index_path(document.id)
    index = faiss.read_index(index_path)

    model = get_model()
    query_embedding = model.encode([query])

    distance, indices = index.search(query_embedding, top_k)

    chunks = DocumentChunk.objects.filter(document=document).order_by('chunk_index')
    chunk_list = list(chunks)

    results = []
    for idx in indices[0]:
        if idx < len(chunk_list):
            results.append(chunk_list[idx].content)

    return results

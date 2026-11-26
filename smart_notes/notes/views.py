from django.shortcuts import render, redirect, get_object_or_404
from .models import Document, Summary, QuizQuestion
from .services.summarizer import generate_summary
from .services.pdf_parser import extract_text_from_pdf
from .services.quiz_generator import generate_quiz
from .services.vector_store import build_index_for_document
from .services.chat import answer_question

def upload_and_process(request, doc_id):
    document = get_object_or_404(Document, id=doc_id)
    if not document.processed:
        text = extract_text_from_pdf(document.file.path)
        document.extracted_text = text
        document.processed = True
        document.save()
    return render(request, 'notes/document_detail.html', {'document': document})    

def generate_document_summary(request, doc_id):
    document = get_object_or_404(Document, id=doc_id)

    if not document.extracted_text:
        return render(request, 'notes/document_detail.html',{
            'document' :document,
            'error': 'No extracted text available. Process the document first.'
        })
    summary, created = Summary.objects.get_or_create(document=document)
    if created or not summary.content:
        summary.content = generate_summary(document.extracted_text)
        summary.save()

    return render(request, 'notes/document_detail.html', {
        'document': document,
        'summary': summary
    })    


def generate_document_quiz(request, doc_id):
    document = get_object_or_404(Document, id=doc_id)

    if not document.extracted_text:
        return render(request, 'notes/document_detail.html',{
            'document': document,
            'error': 'No extracted text available. Process the document first.'
        })

    existing_questions = document.questions.all()
    if not existing_questions.exists():
        quiz_data = generate_quiz(document.extracted_text)
        for item in quiz_data:
            QuizQuestion.objects.create(
                document=document,
                question=item['question'],
                answer=item['answer'],
                difficulty=item['difficulty']
            )
        existing_questions = document.questions.all()

    return render(request, 'notes/document_detail.html',{
        'document': document,
        'questions': existing_questions
    })        

def build_document_index(request, doc_id):
    document = get_object_or_404(Document, id=doc_id)

    if not document.extracted_text:
        return render(request, 'notes/document_detail.html',{
            'document': document,
            'error': 'No extracted text available. Process the document first.'
        })
    
    num_chunks = build_index_for_document(document)

    return render(request, 'notes/document_detail.html', {
        'document': document,
        'index_status': f'Index built successfully with {num_chunks} chunks.'
    })

def ask_document_question(request, doc_id):
    document = get_object_or_404(Document, id=doc_id)
    answer = None
    question = None

    if request.method == 'POST':
        question = request.POST.get('question')
        if question:
            answer = answer_question(document, question)

    return render(request, 'notes/document_detail.html', {
        'document': document,
        'question': question,
        'answer': answer
    })        

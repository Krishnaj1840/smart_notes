from django.urls import path
from . import views

urlpatterns = [
    path('document/<int:doc_id>/process/', views.upload_and_process, name='process_document'),
    path('document/<int:doc_id>/summary/',views.generate_document_summary, name='generate_summary'),
    path('document/<int:doc_id>/quiz/', views.generate_document_quiz, name='generate_quiz'),
    path('document/<int:doc_id>/build_index/',views.build_document_index, name='build_index'),
    path('document/<int:doc_id>/ask/', views.ask_document_question, name='ask_question'),
]
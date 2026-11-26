from django.db import models
from django.contrib.auth.models import User

class Document(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=255)
    file = models.FileField(upload_to='documents/')
    extracted_text = models.TextField(blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)
    processed = models.BooleanField(default=False)

class Summary(models.Model):
    document = models.OneToOneField(Document, on_delete=models.CASCADE)
    content = models.TextField()
    generated_at = models.DateTimeField(auto_now_add=True)


class QuizQuestion(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE, related_name='questions')
    question = models.TextField()
    answer = models.TextField()
    difficulty = models.CharField(max_length=20, choices=[('easy','Easy'),('medium','Medium'),('hard','Hard')])


class DocumentChunk(models.Model):
    document = models.ForeignKey(Document, on_delete=models.CASCADE,related_name='chunks')
    chunk_index = models.IntegerField()
    content = models.TextField()
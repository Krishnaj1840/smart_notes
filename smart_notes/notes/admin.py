from django.contrib import admin
from .models import Document, Summary, QuizQuestion

admin.site.register(Document)
admin.site.register(Summary)
admin.site.register(QuizQuestion)
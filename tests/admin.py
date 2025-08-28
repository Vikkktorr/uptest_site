from django.contrib import admin
from .models import Discipline, Test, Question, Choice

admin.site.register(Discipline)

admin.site.register(Test)
admin.site.register(Question)
admin.site.register(Choice)


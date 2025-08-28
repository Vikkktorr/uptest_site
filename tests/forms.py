from django import forms
from django.forms import ModelForm
from .models import Choice,Discipline, Test, Question

class AnswerForm(forms.Form):
    def __init__(self, *args, **kwargs):
        questions = kwargs.pop('questions')
        super().__init__(*args, **kwargs)
        for question in questions:
            self.fields['question_{}'.format(question.id)] = forms.ModelChoiceField(
                queryset=Choice.objects.filter(question=question),
                widget=forms.RadioSelect,
                label=question.question_text
            )

class PendingTestForm(forms.ModelForm):
    class Meta:
        model = Test
        fields = ['discipline', 'name']
        labels = {
            'discipline': 'Предмет',
            'name': 'Название теста'
        }

class PendingQuestionForm(forms.ModelForm):
    class Meta:
        model = Question
        fields = ['question_text']
        labels = {
            'question_text': 'Текст вопроса'
        }

class PendingChoiceForm(forms.ModelForm):
    class Meta:
        model = Choice
        fields = ['choice_text', 'is_correct']
        labels = {
            'choice_text': 'Текст варианта ответа',
            'is_correct': 'Правильный ответ'
        }


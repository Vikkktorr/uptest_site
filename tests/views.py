from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.core.mail import send_mail
from django.conf import settings
from .models import Discipline, Test, Question, TestResult, Choice
from django.views.generic import DetailView
from .forms import AnswerForm
def tests(request):
    test = Discipline.objects.all()
    test2 = Test.objects.all()
    return render(request, 'tests/tests.html', {'test': test, 'test2':test2})

def test_list(request):
    tests = Test.objects.all()
    return render(request, 'tests/test_list.html', {'tests': tests})

def take_test(request, test_id):
    test = Test.objects.get(id=test_id)
    discipline = test.discipline
    questions = Question.objects.filter(test=test)
    if request.method == 'POST':
        form = AnswerForm(request.POST, questions=questions)
        if form.is_valid():
            score = calculate_score(form.cleaned_data)
            max_score = calculate_max_score(questions)
            percentage = calculate_percentage(score, max_score)

            # Сохраняем результаты теста в базе данных
            TestResult.objects.create(user=request.user, test=test, score=score)
            return JsonResponse({'score': score, 'max_score': max_score, 'percentage': percentage})
    else:
        form = AnswerForm(questions=questions)
    return render(request, 'tests/take_test.html', {'test': test, 'questions': questions, 'form': form, 'discipline': discipline})

def test_result(request):
    test_results = TestResult.objects.filter(user=request.user)
    return render(request, 'tests/test_result.html', {'test_results': test_results})
def calculate_score(answers):
    score = 0
    for question, choice in answers.items():
        if choice.is_correct:
            score += 1
    return score

def calculate_max_score(questions):
    max_score = 0
    for question in questions:

        correct_choices = question.choice_set.filter(is_correct=True)

        max_score += correct_choices.count()
    return max_score

def calculate_percentage(score, max_score):
    if max_score == 0:
        return 0
    return (score / max_score) * 100



def take_russian_test(request):
    russian_tests = Test.objects.filter(discipline__name='Русский язык')
    return render(request, 'tests/russian_test.html', {'tests': russian_tests})

def take_math_test(request):
    math_tests = Test.objects.filter(discipline__name='Информатика')
    return render(request, 'tests/math_test.html', {'tests': math_tests})

def take_geo_test(request):
    geo_tests = Test.objects.filter(discipline__name='География')
    return render(request, 'tests/geo_test.html', {'tests': geo_tests})

def take_biology_test(request):
    biology_tests = Test.objects.filter(discipline__name='Биология')
    return render(request, 'tests/biology_test.html', {'tests': biology_tests})

def take_history_test(request):
    history_tests = Test.objects.filter(discipline__name='История')
    return render(request, 'tests/history_test.html', {'tests': history_tests})

def take_literature_test(request):
    literature_tests = Test.objects.filter(discipline__name='Литература')
    return render(request, 'tests/literature_test.html', {'tests': literature_tests})


#def question_list(request, test_id):
 #   questions = Question.objects.filter(test_id=test_id)
 #   return render(request, 'question_list.html', {'questions': questions})
#class TestDetailView(DetailView):
 #   model = Test
  #  template_name = 'tests/details_view.html'
   # context_object_name = 'testo'
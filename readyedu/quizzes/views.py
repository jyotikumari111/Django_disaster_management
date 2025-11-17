from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse

from .forms import QuizForm
from .models import Quiz, QuizAttempt


@login_required
def quiz_list(request):
    quizzes = Quiz.objects.prefetch_related('questions', 'module')
    user_attempts = {
        attempt.quiz_id: attempt for attempt in QuizAttempt.objects.filter(user=request.user)
    }
    for quiz in quizzes:
        quiz.user_attempt = user_attempts.get(quiz.id)
    return render(request, 'quizzes/quiz_list.html', {'quizzes': quizzes})


@login_required
def take_quiz(request, pk):
    quiz = get_object_or_404(Quiz.objects.prefetch_related('questions'), pk=pk)
    questions = quiz.questions.all()
    if not questions.exists():
        messages.warning(request, "This quiz doesn't have any questions yet. Check back soon.")
        return redirect('quizzes:quiz_list')

    if request.method == 'POST':
        form = QuizForm(request.POST, questions=questions)
        if form.is_valid():
            total_questions = questions.count()
            correct_answers = 0
            for question in questions:
                user_choice = form.cleaned_data.get(str(question.pk))
                if user_choice == question.correct_option:
                    correct_answers += 1
            score = round((correct_answers / total_questions) * 100)
            attempt, created = QuizAttempt.objects.update_or_create(
                user=request.user,
                quiz=quiz,
                defaults={'score': score},
            )
            if score >= quiz.passing_score:
                messages.success(request, f"Great job! You scored {score}% and passed the quiz.")
            else:
                messages.info(request, f"You scored {score}%. Review the module and try again for {quiz.passing_score}% or higher.")
            return redirect(reverse('quizzes:quiz_result', args=[quiz.pk, attempt.pk]))
    else:
        form = QuizForm(questions=questions)

    return render(request, 'quizzes/take_quiz.html', {'quiz': quiz, 'form': form, 'questions': questions})


@login_required
def quiz_result(request, quiz_pk, attempt_pk):
    quiz = get_object_or_404(Quiz, pk=quiz_pk)
    attempt = get_object_or_404(QuizAttempt, pk=attempt_pk, quiz=quiz, user=request.user)
    return render(request, 'quizzes/quiz_result.html', {'quiz': quiz, 'attempt': attempt})

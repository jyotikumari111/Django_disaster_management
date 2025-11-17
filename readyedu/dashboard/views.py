from django.contrib.auth.decorators import login_required
from django.db.models import Count
from django.shortcuts import render

from feedback.models import Feedback
from learning.models import Module
from quizzes.models import Quiz, QuizAttempt


def landing(request):
    return render(request, 'landing.html')


@login_required
def home(request):
    modules = Module.objects.all()
    featured_modules = modules.filter(featured=True)[:3]
    if not featured_modules:
        featured_modules = modules.order_by('title')[:3]

    attempts = list(
        QuizAttempt.objects.filter(user=request.user)
        .select_related('quiz')
        .order_by('-completed_at')
    )
    total_attempts = len(attempts)
    passed_attempts = sum(1 for attempt in attempts if attempt.passed())
    pass_rate = round((passed_attempts / total_attempts) * 100) if total_attempts else 0

    quizzes_to_try = (
        Quiz.objects.annotate(total_questions=Count('questions'))
        .exclude(attempts__user=request.user)
        .order_by('-total_questions', 'title')[:3]
    )

    latest_feedback = Feedback.objects.filter(user=request.user).order_by('-created_at')[:3]

    context = {
        'featured_modules': featured_modules,
        'recent_attempts': attempts[:5],
        'quizzes_to_try': quizzes_to_try,
        'latest_feedback': latest_feedback,
        'metrics': {
            'modules_total': modules.count(),
            'quizzes_taken': total_attempts,
            'pass_rate': pass_rate,
            'feedback_submitted': Feedback.objects.filter(user=request.user).count(),
        },
    }
    return render(request, 'dashboard/home.html', context)

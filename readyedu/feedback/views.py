from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render

from .forms import FeedbackForm


@login_required
def submit_feedback(request):
    if request.method == 'POST':
        form = FeedbackForm(request.POST)
        if form.is_valid():
            feedback = form.save(commit=False)
            feedback.user = request.user
            feedback.save()
            messages.success(request, "Thank you for your feedback! Your input helps us improve campus readiness.")
            return redirect('dashboard:home')
    else:
        form = FeedbackForm()

    # Get user's recent feedback
    recent_feedback = request.user.feedback_entries.all()[:5]

    return render(request, 'feedback/submit.html', {
        'form': form,
        'recent_feedback': recent_feedback,
    })

from django.contrib.auth import get_user_model
from django.db import models

User = get_user_model()


class Feedback(models.Model):
    CATEGORY_CHOICES = [
        ('general', 'General Feedback'),
        ('module', 'Module Suggestion'),
        ('quiz', 'Quiz Improvement'),
        ('feature', 'Feature Request'),
        ('bug', 'Bug Report'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='feedback_entries')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='general')
    message = models.TextField(help_text="Share your thoughts, suggestions, or concerns.")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = 'Feedback'

    def __str__(self):
        return f"{self.user.username} - {self.get_category_display()} - {self.created_at.strftime('%Y-%m-%d')}"

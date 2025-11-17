from django.contrib import admin

from .models import Question, Quiz, QuizAttempt


class QuestionInline(admin.TabularInline):
    model = Question
    extra = 1
    fields = ('prompt', 'option_a', 'option_b', 'option_c', 'option_d', 'correct_option')


@admin.register(Quiz)
class QuizAdmin(admin.ModelAdmin):
    list_display = ('title', 'module', 'passing_score', 'question_count')
    list_filter = ('module',)
    search_fields = ('title', 'description')
    inlines = [QuestionInline]


@admin.register(QuizAttempt)
class QuizAttemptAdmin(admin.ModelAdmin):
    list_display = ('user', 'quiz', 'score', 'completed_at')
    list_filter = ('quiz', 'score')
    search_fields = ('user__username', 'quiz__title')

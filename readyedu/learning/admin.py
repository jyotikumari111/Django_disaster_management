from django.contrib import admin

from .models import Module


@admin.register(Module)
class ModuleAdmin(admin.ModelAdmin):
    list_display = ('title', 'difficulty', 'estimated_minutes', 'featured', 'updated_at')
    list_filter = ('difficulty', 'featured')
    search_fields = ('title', 'summary')

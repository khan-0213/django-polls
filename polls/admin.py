from django.contrib import admin
from .models import Poll, Choice, Vote

# Register your models here.


class ChoiceInline(admin.TabularInline):
    model = Choice
    extra = 3

@admin.register(Poll)
class PollAdmin(admin.ModelAdmin):
    inlines = [ChoiceInline]
    list_display = ['question', 'created_by', 'is_active', 'created_at']
    list_filter = ['is_active']
    search_fields = ['question']

admin.site.register(Vote)



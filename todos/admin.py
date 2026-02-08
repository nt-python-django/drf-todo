from django.contrib import admin
from .models import Todo

@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'category', 'status', 'deadline', 'created_at')
    list_filter = ('status', 'category', 'user')
    search_fields = ('name', 'description', 'user__username')
    ordering = ('-created_at',)
    date_hierarchy = 'deadline'

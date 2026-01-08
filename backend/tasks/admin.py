from django.contrib import admin
from .models import Task

@admin.register(Task)
class TaskAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'completed', 'user_id')

    def get_queryset(self, request):
        return super().get_queryset(request).using('tasks_db')

    def save_model(self, request, obj, form, change):
        obj.save(using='tasks_db')

    def delete_model(self, request, obj):
        obj.delete(using='tasks_db')

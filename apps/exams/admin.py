from django.contrib import admin
from .models import Result

@admin.register(Result)
class ResultAdmin(admin.ModelAdmin):
    list_display = ("student", "subject", "examination", "marks_obtained", "maximum_marks")
    list_filter = ("examination", "subject")

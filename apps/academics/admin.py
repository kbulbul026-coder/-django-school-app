from django.contrib import admin
from .models import Course, Feedback, LeaveApplication, StaffProfile, StudentProfile, Subject

admin.site.register(Course)
admin.site.register(StaffProfile)
admin.site.register(StudentProfile)
admin.site.register(Subject)
admin.site.register(LeaveApplication)
admin.site.register(Feedback)

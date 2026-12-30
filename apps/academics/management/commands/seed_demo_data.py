from datetime import date
from django.core.management.base import BaseCommand
from django.db import transaction
from apps.accounts.models import User
from apps.academics.models import Course, StaffProfile, StudentProfile, Subject
from apps.attendance.models import Attendance
from apps.exams.models import Result


class Command(BaseCommand):
    help = "Populate demo data for HOD, Staff, Student, Course, Subject, Attendance, and Result"

    @transaction.atomic
    def handle(self, *args, **options):
        hod, created = User.objects.get_or_create(
            username="hod_admin",
            defaults={"email": "hod@school.local", "role": User.Role.HOD, "is_staff": True},
        )
        if created:
            hod.set_password("DemoPass123!")
            hod.save()

        staff_user, created = User.objects.get_or_create(
            username="teacher1",
            defaults={"email": "teacher1@school.local", "role": User.Role.STAFF, "first_name": "Anita", "last_name": "Sharma"},
        )
        if created:
            staff_user.set_password("DemoPass123!")
            staff_user.save()

        student_user, created = User.objects.get_or_create(
            username="student1",
            defaults={"email": "student1@school.local", "role": User.Role.STUDENT, "first_name": "Rahul", "last_name": "Verma"},
        )
        if created:
            student_user.set_password("DemoPass123!")
            student_user.save()

        course, _ = Course.objects.get_or_create(code="CS10", defaults={"name": "Class 10 Science"})
        staff_profile, _ = StaffProfile.objects.get_or_create(user=staff_user, defaults={"department": "Science"})
        student_profile, _ = StudentProfile.objects.get_or_create(
            user=student_user,
            defaults={"roll_number": "10A-01", "course": course, "admission_year": 2026},
        )
        subject, _ = Subject.objects.get_or_create(
            code="PHY101",
            defaults={"name": "Physics", "course": course, "staff": staff_profile},
        )

        Attendance.objects.get_or_create(
            subject=subject,
            student=student_profile,
            date=date.today(),
            defaults={"present": True, "recorded_by": staff_user},
        )
        Result.objects.get_or_create(
            student=student_profile,
            subject=subject,
            examination="Mid-Term 2026",
            defaults={"marks_obtained": 88, "maximum_marks": 100, "added_by": staff_user},
        )

        self.stdout.write(self.style.SUCCESS("Demo data seeded! Login password for all demo users: DemoPass123!"))

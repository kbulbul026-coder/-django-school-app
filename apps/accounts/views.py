from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect, render
from apps.academics.models import Course, LeaveApplication, StaffProfile, StudentProfile, Subject
from apps.attendance.models import Attendance
from apps.exams.models import Result
from .decorators import role_required
from .models import User


@login_required
def dashboard_redirect(request):
    if request.user.is_superuser or request.user.role == User.Role.HOD:
        return redirect("hod_dashboard")
    if request.user.role == User.Role.STAFF:
        return redirect("staff_dashboard")
    return redirect("student_dashboard")


@role_required(User.Role.HOD)
def hod_dashboard(request):
    context = {
        "student_count": StudentProfile.objects.count(),
        "staff_count": StaffProfile.objects.count(),
        "course_count": Course.objects.count(),
        "subject_count": Subject.objects.count(),
        "pending_leaves": LeaveApplication.objects.filter(
            status=LeaveApplication.Status.PENDING
        ).count(),
    }
    return render(request, "accounts/hod_dashboard.html", context)


@role_required(User.Role.STAFF)
def staff_dashboard(request):
    staff_profile = getattr(request.user, "staff_profile", None)
    subjects = Subject.objects.filter(staff=staff_profile).select_related("course") if staff_profile else []
    context = {
        "staff_profile": staff_profile,
        "subjects": subjects,
    }
    return render(request, "accounts/staff_dashboard.html", context)


@role_required(User.Role.STUDENT)
def student_dashboard(request):
    student_profile = getattr(request.user, "student_profile", None)
    attendances = Attendance.objects.filter(student=student_profile) if student_profile else Attendance.objects.none()
    total_classes = attendances.count()
    present_classes = attendances.filter(present=True).count()
    attendance_pct = round((present_classes / total_classes) * 100, 1) if total_classes > 0 else 0

    results = (
        Result.objects.filter(student=student_profile).select_related("subject")
        if student_profile
        else []
    )
    context = {
        "student_profile": student_profile,
        "total_classes": total_classes,
        "present_classes": present_classes,
        "attendance_pct": attendance_pct,
        "results": results,
    }
    return render(request, "accounts/student_dashboard.html", context)

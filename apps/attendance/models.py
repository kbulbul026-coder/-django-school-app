from django.conf import settings
from django.db import models


class Attendance(models.Model):
    subject = models.ForeignKey(
        "academics.Subject",
        on_delete=models.CASCADE,
        related_name="attendances",
    )
    student = models.ForeignKey(
        "academics.StudentProfile",
        on_delete=models.CASCADE,
        related_name="attendances",
    )
    date = models.DateField()
    present = models.BooleanField(default=False)
    recorded_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="recorded_attendances",
    )

    class Meta:
        ordering = ["-date"]
        constraints = [
            models.UniqueConstraint(
                fields=["subject", "student", "date"],
                name="unique_student_subject_attendance_per_day",
            )
        ]

    def __str__(self):
        status = "Present" if self.present else "Absent"
        return f"{self.student.roll_number} | {self.subject.code} | {self.date} ({status})"

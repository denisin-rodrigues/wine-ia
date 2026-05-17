from django.db import models
from django.contrib.auth import get_user_model
from core.models import AbstractBaseModel
from schools.models import School
from courses.models import Course

User = get_user_model()

class Enrollment(AbstractBaseModel):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name='enrollments')
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('student', 'course')

    def __str__(self):
        return f"{self.student.get_short_name()} - {self.course.name}"

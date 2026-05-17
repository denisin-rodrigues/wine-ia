from django.db import models
from core.models import AbstractBaseModel
from schools.models import School
from django.core.validators import FileExtensionValidator

class Course(AbstractBaseModel):
    school = models.ForeignKey(School, on_delete=models.CASCADE, related_name='courses')
    name = models.CharField(max_length=255)
    slug = models.SlugField(max_length=255)
    description = models.TextField(blank=True)
    syllabus = models.TextField(blank=True, help_text="Ementa do curso")
    is_active = models.BooleanField(default=True)

    class Meta:
        unique_together = ('school', 'slug')

    def __str__(self):
        return self.name

class CourseMaterial(AbstractBaseModel):
    TYPE_CHOICES = (
        ('pdf', 'PDF'),
        ('md', 'Markdown'),
    )

    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='materials')
    title = models.CharField(max_length=255)
    file_type = models.CharField(max_length=10, choices=TYPE_CHOICES)
    file = models.FileField(
        upload_to='course_materials/',
        validators=[FileExtensionValidator(allowed_extensions=['pdf', 'md'])]
    )
    is_processed = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.title} ({self.course.name})"

from django.db import models
from core.models import AbstractBaseModel
from courses.models import Course, CourseMaterial

class Agent(AbstractBaseModel):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='agents')
    name = models.CharField(max_length=255)
    communication_style = models.CharField(max_length=255)
    system_prompt = models.TextField()
    faiss_index_path = models.CharField(max_length=500, blank=True)
    is_trained = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.name} ({self.course.name})"

class DocumentChunk(AbstractBaseModel):
    agent = models.ForeignKey(Agent, on_delete=models.CASCADE, related_name='chunks')
    material = models.ForeignKey(CourseMaterial, on_delete=models.CASCADE, related_name='chunks')
    chunk_text = models.TextField()
    chunk_index = models.IntegerField()

    def __str__(self):
        return f"Chunk {self.chunk_index} - {self.material.title}"

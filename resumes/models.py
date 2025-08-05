from django.db import models

def upload_to(instance, filename):
    return f"resumes/{instance.name}_{filename}"

class Resume(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    position = models.CharField(max_length=100)
    resume = models.FileField(upload_to=upload_to)

    def __str__(self):
        return f"{self.name} - {self.position}"

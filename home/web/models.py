from django.db import models

# Create your models here.
class Student(models.Model):
    student = models.CharField(max_length=200)
    student_id = models.CharField(max_length=5)
    is_present = models.BooleanField()
    date = models.DateField()
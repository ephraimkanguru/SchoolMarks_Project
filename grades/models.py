from django.db import models
from django.contrib.auth.models import User

GRADE_CHOICES = [(str(i), f"Grade {i}") for i in range(1, 7)]
SUBJECTS = [
    ("English", "English"),
    ("Kiswahili", "Kiswahili"),
    ("Math", "Math"),
    ("Science", "Science"),
    ("Social Studies", "Social Studies"),
    ("Creative Arts", "Creative Arts"),
]

class Student(models.Model):
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    grade = models.CharField(max_length=1, choices=GRADE_CHOICES)

    def __str__(self):
        return f"{self.first_name} {self.last_name} - Grade {self.grade}"

class Mark(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    subject = models.CharField(max_length=50, choices=SUBJECTS)
    marks_obtained = models.PositiveIntegerField()
    entered_by = models.ForeignKey(User, on_delete=models.CASCADE)
    date_entered = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student} - {self.subject}: {self.marks_obtained}"

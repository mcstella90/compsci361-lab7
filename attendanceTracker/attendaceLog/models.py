from django.db import models

# Create your models here.
class AttendanceLog(models.Model):
    student_name = models.CharField(max_length=100)
    course = models.CharField(max_length=100)
    attendance_date= models.DateField()

    def __str__(self):
        return f"{self.student_name} - {self.course} ({self.attendance_date})"
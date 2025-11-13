from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=10)
    usn = models.AutoField(primary_key=True)
    age = models.IntegerField(default=10)
    email = models.CharField(max_length=50, default="")

class Subject(models.Model):
    subject_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50)

class Enrollments(models.Model):
    usn = models.ForeignKey(
        Student,
        on_delete=models.CASCADE,
        related_name='student_enrollments'
    )
    subject_id = models.ForeignKey(
        Subject,
        on_delete=models.CASCADE,
        related_name='subject_enrollments'
    )


class Professor(models.Model):
    name = models.CharField(max_length=10)
    id = models.AutoField(primary_key=True)
    age = models.IntegerField(default=10)
    email = models.CharField(max_length=50, default="")

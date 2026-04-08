from django.db import models

class Teacher(models.Model):
    name = models.CharField(max_length=100)
    experience =  models.IntegerField()


class Course(models.Model):
    title = models.CharField(max_length=100)
    price = models.IntegerField()
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE)


class Student(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    course = models.ForeignKey(Course, on_delete=models.CASCADE)


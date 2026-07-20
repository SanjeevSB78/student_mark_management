from django.db import models

class Student(models.Model):
    name = models.CharField(max_length=100)
    maths = models.IntegerField()
    science = models.IntegerField()
    english = models.IntegerField()

    def __str__(self):
        return self.name
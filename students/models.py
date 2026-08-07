from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Students(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15)
    course = models.ForeignKey(
        Course, on_delete=models.CASCADE, related_name="students"
    )
    is_active = models.BooleanField(default=True)
    joined_date = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.name


class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField(default=0)  # add this
    subject = models.CharField(max_length=150)
    message = models.TextField()

    def __str__(self):
        return self.name

class about (models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    age = models.IntegerField(default=0)  # add this
    subject = models.CharField(max_length=150)
    message = models.TextField()

    def __str__(self):
        return self.name

        
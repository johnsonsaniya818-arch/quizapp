from django.db import models

from django.db import models

from django.contrib.auth.models import AbstractUser

class User(AbstractUser):

    phone=models.CharField(max_length=200,unique=True)

class Language(models.Model):

    name=models.CharField(max_length=200)

    def __str__(self):
        return self.name

class Quizz(models.Model):

    title=models.CharField(max_length=200)

    created_at=models.DateTimeField(auto_now_add=True)

    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name="quizzes")

    language_object=models.ForeignKey(Language,on_delete=models.CASCADE,related_name="quizzes")

    LEVEL_OPTIONS=(
        ("easy","easy"),
        ("intermediate","intermediate"),
        ("advanced","advanced")
    )

    level=models.CharField(max_length=200,choices=LEVEL_OPTIONS)

    def __str__(self):
        return self.title

class Question(models.Model):

    query=models.CharField(max_length=200)

    quiz_object=models.ForeignKey(Quizz,on_delete=models.CASCADE,related_name="questions")

    owner=models.ForeignKey(User,on_delete=models.CASCADE,related_name="questions")

    def __str__(self):
        return self.query

class Choices(models.Model):

    choice=models.CharField(max_length=200)

    is_correct=models.BooleanField(default=False)

    query_object=models.ForeignKey(Question,on_delete=models.CASCADE,related_name="choices")

    def __str__(self):
        return self.choice


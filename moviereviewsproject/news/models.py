from django.db import models

# Create your models here.
class News(models.Model):
    Headline=models.CharField(max_length=100)
    body=models.TextField()
    data=models.DateField()
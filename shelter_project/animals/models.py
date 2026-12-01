from django.db import models

# Create your models here.
class Animal(models.Model):
    name =models.CharField(max_length=50)
    species =models.CharField(max_length=30)
    age = models.IntegerField()
    description = models.TextField()
    photo = models.ImageField(upload_to='animals/images/')
    arrival_date = models.DateField()
    adopted = models.BooleanField(default=False)

    def __str__(self):
      return self.name

    

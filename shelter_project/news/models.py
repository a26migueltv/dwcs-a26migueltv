from django.db import models

# Create your models here.

class Post(models.Model):
    title = models.CharField(max_length=100)
    body = models.TextField()
    date = models.DateField()
    image = models.ImageField(upload_to='news/images', blank=True,null=True)
    def __str__(self):
      return self.title
    
        

    

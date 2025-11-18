from django.db import models

# Create your models here.
class Job(models.Model):                 #model class
    image=models.ImageField(upload_to='images')
    summary=models.CharField(max_length=150)
    description=models.CharField(max_length=1000)

    def __str__(self):       #special method -- admin page la obj1,obj2... theriyama summary show aga use...
        return self.summary
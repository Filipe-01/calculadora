from django.db import models

# Create your models here.
class calculadora(models.Model):
    STATUS_CHOIES =[
        ('E', 'economico'),
        ('M', 'Media'),
        ('b', 'consumo elevado'),
    ]
    title = models.CharField(max_length =255)
    description = models.TextField()
    status = models.CharField(max_length=1, choices=STATUS_CHOIES, default= 'M')
    def __str__(self)-> str:
        return self.title
    


   
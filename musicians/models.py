from django.db import models

# Create your models here.
class Musician(models.Model):
      first_name = models.CharField(max_length=100)
      last_name = models.CharField(max_length=100)
      email = models.EmailField(unique=True,blank=True,null=True)
      phone_number = models.CharField(max_length=15)
      # instrument = models.CharField(max_length=50)
      INSTRUMENT_CHOICES = [
        ('Guitar', "Guitar"),
        ('Drums', "Drums"),
        ('Piano', "Piano"),
    ]
      instrument = models.CharField(choices=INSTRUMENT_CHOICES,max_length=50)
      
      def __str__(self):
            return self.first_name
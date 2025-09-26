from django.db import models
from musicians.models import Musician
# Create your models here.
class Album(models.Model):
      Album_name = models.CharField(max_length=50)
      Album_Release_Date = models.DateField()
      musician = models.ForeignKey(Musician,blank=True,null=True,on_delete=models.CASCADE,related_name="albums")
      # related_name use kora holo jate musician model theke musician model . albums diye album ke access korete
      Rating_Choose = [
            (1 , 'One'),
            (2,'Two'),
            (3,"Three"),
            (4,'Four'),
            (5,'Five')
            
      ]
      
      
      Rating = models.IntegerField(choices=Rating_Choose,default = 3) # by defalut rating 3 hobe
      
      
      
      def __str__(self):
            return self.Album_name
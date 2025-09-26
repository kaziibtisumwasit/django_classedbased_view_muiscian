from django.shortcuts import render
from musicians.models import Musician
from django.views.generic import ListView

# class home(ListView):
#       model = Musician
#       template_name = 'home.html'
#       content_object_name  = "data" # Musician model er objects ghula "data" context akare frontend e pass korlam
#       # context_object => Musician.objects.all()
#       # queryset = Musician.objects.prefetch_related('album')


def home(request):
      data = Musician.objects.all()
      return render(request,"home.html",{'data' : data})
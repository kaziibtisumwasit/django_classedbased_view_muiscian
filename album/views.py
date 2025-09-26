from django.shortcuts import render
from .models import Album
from .import forms
from django.views.generic import CreateView
from django.urls import reverse_lazy
# Create your views here.


class AddAlbum(CreateView):
      model = Album # 
      form_class = forms.AddAlbumForm
      
      template_name = 'addALbum.html' # form_class er form ta ei template_name er HTML file e render hobe
      success_url = reverse_lazy('home')
      def form_valid(self,form): #check Form validity
            form.instance.Musician = self.request.user
            return super().form_valid(form)
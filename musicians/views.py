from django.shortcuts import render
from django.views.generic import CreateView,UpdateView,DeleteView
from django.urls import reverse_lazy
from django.contrib import messages
from .import models
from .import forms
# Create your views here.
class addMusician(CreateView):
      model = models.Musician # kon model e add hobe data
      form_class = forms.musicianForms # kon form er through te data input nibo
      template_name='addmusician.html' # kon html file ta render hobe
      success_url = reverse_lazy('home') # kon url e redirect hobe
      def form_valid(self, form): #form ta valid naki check
            return super().form_valid(form)
      
      
class editMusician(UpdateView):
      model = models.Musician
      form_class = forms.musicianForms
      template_name = 'addmusician.html'
      pk_url_kwarg = 'id' # urls theke je id ta catch kortesi
      success_url = reverse_lazy('home') 
      
      
      
class DeleteMusician(DeleteView):
      model = models.Musician
      template_name = 'delete.html' # delete e must be ekta html templates e render korte hobe
      success_url = reverse_lazy('home')
      pk_url_kwarg = 'id'
      
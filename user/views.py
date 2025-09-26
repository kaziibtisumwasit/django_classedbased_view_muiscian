from django.shortcuts import render,redirect
from django.urls import reverse_lazy
from django.views.generic import CreateView
from django.contrib.auth.views import LoginView,LogoutView

from django.contrib.auth import logout
from django.contrib import messages
from .forms import userCreationForm
# Create your views here.


class userRegister(CreateView):
      form_class = userCreationForm #forms theke forms ta nilam
      template_name = "adduser.html" # form ta HTML file e render korlam
      success_url = reverse_lazy('home')
      extra_context = {"title" : "Create New Account"}
      # extra_context = {"button" : "Sign In"}
      #using extra_context => we using only one if we want to use multiple extra_context then need to use get_context_data functions
      
      def get_context_data(self,**kwargs):
            context = super().get_context_data(**kwargs)
            # context["title"] = "Create Account"
            context["button"] = "Sign In"
            return context




class userLogin(LoginView):
      template_name ='adduser.html'
      
      def get_success_url(self):
            return reverse_lazy('home')
      def form_valid(self,form):
            messages.success(self.request,"You are Logged in successfully !")
            return super().form_valid(form)
      def form_invalid(self,form):
            messages.warning(self.request,"Login Informantion Incorrect ")
            return super().form_invalid(form)
      
      def get_context_data(self,**kwargs):
            context = super().get_context_data(**kwargs)
            context['title'] = "User Login"
            context["button"] = "Login"
            return context




# class userLogout(LogoutView):
#       # no need to create views in views file we can logout use directly from urls
#       next_page = reverse_lazy('home')

def userLogout(request):
      logout(request)
      return redirect('home')
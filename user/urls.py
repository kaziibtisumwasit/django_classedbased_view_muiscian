from django.urls import path
from . import views
from django.contrib.auth.views import LogoutView

urlpatterns = [
    path('register/',views.userRegister.as_view(),name='register'),
    path('user_login',views.userLogin.as_view(),name='login'),
    path('user_logout',LogoutView.as_view(next_page="home"),name='logout'),
    path('logout',views.userLogout,name='user_logout'),
]

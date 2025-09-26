from django.urls import path

from .import views
urlpatterns = [
    path('add_musician/',views.addMusician.as_view(),name='addMusician'),
    path('edit_musician/<int:id>',views.editMusician.as_view(),name='editmusician'),
    path('deletemusician/<int:id>',views.DeleteMusician.as_view(),name='delete')
]

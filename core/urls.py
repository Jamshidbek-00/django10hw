from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='core'),
    path('kategoriya/', views.kategoriya, name='kategoriya')
]
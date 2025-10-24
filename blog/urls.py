from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='blog_index'),
    path('post/<int:ano>/<slug:slug>/', views.post, name='post'),
    path('autor/<str:nome>/', views.autor, name='autor'),
]

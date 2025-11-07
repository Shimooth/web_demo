from django.urls import path
from . import views

app_name = 'home'

urlpatterns = [
    path('', views.index, name='index'),
    path('news/', views.news_list, name='news_list'),
    path('news/<str:category>/', views.news_list, name='news_list_by_category'),
    path('news/detail/<int:pk>/', views.news_detail, name='news_detail'),
]

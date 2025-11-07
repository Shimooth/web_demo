from django.urls import path
from . import views

app_name = 'news'

urlpatterns = [
    path('', views.home_view, name='home'),
    path('list/', views.NewsListView.as_view(), name='list'),
    path('<int:pk>/', views.NewsDetailView.as_view(), name='detail'),
]
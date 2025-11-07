from django.urls import path
from . import views

app_name = 'download'

urlpatterns = [
    path('', views.download_list, name='download_list'),
    path('<str:category>/', views.download_list, name='download_list_by_category'),
    path('file/<int:pk>/', views.download_file, name='download_file'),
]

from django.urls import path
from . import views

app_name = 'policy'

urlpatterns = [
    path('', views.policy_list, name='policy_list'),
    path('<str:category>/', views.policy_list, name='policy_list_by_category'),
    path('detail/<int:pk>/', views.policy_detail, name='policy_detail'),
]

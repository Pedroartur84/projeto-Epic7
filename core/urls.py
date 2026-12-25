from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    path('', views.home, name='home'),
    path('heroes/', views.hero_list, name='hero_list'),
    path('heroes/<slug:slug>/', views.hero_detail, name='hero_detail'),
    path('artifacts/', views.artifact_list, name='artifact_list'),
]

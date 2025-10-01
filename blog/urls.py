from django.urls import path
from .import views

urlpatterns = [
    path('', views.homepage_view, name="manager"),
    path('manager/', views.manage_view, name="manager"),
    path('supervisor/', views.supervisor_view, name="supervisor"),
]
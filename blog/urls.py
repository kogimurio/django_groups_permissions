from django.urls import path
from .import views

urlpatterns = [
    path('', views.homepage_view, name="manager"),
    path('manager/', views.manage_view, name="manager"),
    path('supervisor/', views.supervisor_view, name="supervisor"),
    path('edit/<int:id>/', views.blog_edit_view, name="edit"),
    path('delete/<int:id>/', views.blog_delete, name="delete"),
]
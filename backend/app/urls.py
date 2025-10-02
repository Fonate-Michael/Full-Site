from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('upload/', views.upload_image, name='upload_image'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('modify/<int:image_id>/', views.modify_image, name='modify_image'),
    path('delete/<int:image_id>/', views.delete_image, name='delete_image'),
]

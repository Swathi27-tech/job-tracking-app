from django.urls import path
from .import views

urlpatterns = [
    path('login/',views.login_view,name='login'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('add/',views.add_job,name = 'add_job') ,
    path('register/',views.register,name='register'),
]
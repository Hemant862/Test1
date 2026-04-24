from django.urls import path
from . import views

urlpatterns=[
    path("signup/",views.addUser),
    path('verify/', views.verifyOTP, name='verify_otp'),
    path("login/",views.loginView),
    path('show/',views.show)
]
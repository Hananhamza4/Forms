from django.urls import path
from . import views

urlpatterns = [
    # path("",views.home, name="home"),
    path('contact',views.contact_view, name="contact_view"),
    path('login',views.login_view, name="login_view")
]
from django.urls import path
from .views import pizza_do_dia, promocoes

urlpatterns = [
    path('pizza_do_dia/', pizza_do_dia, name='pizza_do_dia'),
    path('promocoes/', promocoes, name='promocoes'),
]
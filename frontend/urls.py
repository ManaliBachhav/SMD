from django.urls import path
# from .views import index
# from .views import output
from . import views

urlpatterns = [
    #  path('', index, name='index'),
     path('', views.index, name="Index"),
     path("check/", views.checkSpam, name="output"),

]

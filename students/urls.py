from django.urls import path
from students import views

urlpatterns = [

    path("",views.home),

    path("home/",views.home),

    path("welcome/",views.welcome),

    path("contact/",views.contact),

    path("about/",views.about),

    # path("login/",views.login),

    path("student/<int:id>/<str:name>/",views.student)
]
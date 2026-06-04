from django.urls import path
from .views import question1, question2, question3, rectangle_test

urlpatterns = [
    path("q1/", question1),
    path("q2/", question2),
    path("q3/", question3),
    path("rectangle/", rectangle_test),
]
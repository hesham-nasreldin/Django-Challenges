from django.urls import path
from . import views

urlpatterns = [
    path("", view=views.home_page, name="home_page"),
    path("/fizzbuzz", views.fizzbuzz, name="fizzbuzz"),
    path("/word_formatter", views.word_formatter, name="word_formatter"),
    path("/student_grade", views.student_grade, name="student_grade"),
]
from django.urls import path
from . import views

urlpatterns = [
    path("", views.student_list, name="student_list"),
    path("enter_marks/<int:student_id>/", views.enter_marks, name="enter_marks"),
]

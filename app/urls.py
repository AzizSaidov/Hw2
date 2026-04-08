from django.urls import path
from .views import *

urlpatterns = [
    path('students/', get_students),
    path('students/create/', create_student),

    path('teacher/', get_teachers),
    path('teachaer/create', create_teacher),

    path('course/', get_courses),
    path('course/create', create_course),
]
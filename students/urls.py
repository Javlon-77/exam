from django.urls import path
from .views import StudentViewSet, StudentListApi, StudentDetailApi, StudentEditApi, StudentCreateApi, StudentDeleteApi

urlpatterns = [
    path('', StudentViewSet.as_view),
    path('studentlar/', StudentListApi.as_view(), name='barcha_studentlar'),
    path('student/<int:pk>', StudentDetailApi.as_view()),
    path('student/edit/<int:pk>', StudentEditApi.as_view()),
    path('student/create/', StudentCreateApi.as_view()),
    path('student/delete/<int:pk>', StudentDeleteApi.as_view()),
]
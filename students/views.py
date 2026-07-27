from django.views import generic
from rest_framework import viewsets,generics


from .models import Student
from .serializers import StudentSerializer
class StudentViewSet(viewsets.ModelViewSet):
    serializer_class = StudentSerializer
    queryset = Student.objects.all()
class StudentListApi(generics.ListAPIView):
    serializer_class = StudentSerializer
    queryset = Student.objects.all()
class StudentDetailApi(generics.RetrieveAPIView):
    serializer_class = StudentSerializer
    queryset = Student.objects.all()
class StudentEditApi(generics.UpdateAPIView):
    serializer_class = StudentSerializer
    queryset = Student.objects.all()
class StudentDeleteApi(generics.DestroyAPIView):
    serializer_class = StudentSerializer
    queryset = Student.objects.all()
class StudentCreateApi(generics.CreateAPIView):
    serializer_class = StudentSerializer
    queryset = Student.objects.all()
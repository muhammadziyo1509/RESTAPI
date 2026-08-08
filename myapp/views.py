from django.shortcuts import render
from myapp.models import Student
from rest_framework.generics import ListAPIView,ListCreateAPIView,DestroyAPIView,RetrieveUpdateAPIView
from myapp.serializers import StudentSerializer,AddStudentSerializer

class StudentListAPIView(ListAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer




class StudentListCreateAPIView(ListCreateAPIView):
    queryset = Student.objects.all()
    serializer_class = AddStudentSerializer


    

class StudentDestroyAPIView(DestroyAPIView):
    queryset = Student.objects.all()
    serializer_class = StudentSerializer


        

class StudentRetrieveUpdateAPIView(RetrieveUpdateAPIView):
    queryset = Student.objects.all()
    serializer_class = AddStudentSerializer
from rest_framework.serializers import ModelSerializer
from myapp.models import Student

class StudentSerializer(ModelSerializer):
    class Meta:
        model = Student
        fields = ['id','name','yosh']



class AddStudentSerializer(ModelSerializer):
    class Meta:
        model = Student
        fields = ['id','name','yosh','kurs','yonalish']
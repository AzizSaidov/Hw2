from rest_framework import serializers
from .models import *


class TeacherSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teacher
        fields = ['id', 'name', 'experience']




class CourseSerializer(serializers.ModelSerializer):
    teacher = TeacherSerializer(read_only=True)

    teacher_id = serializers.PrimaryKeyRelatedField(
        queryset=Teacher.objects.all(),
        source='teacher',
        write_only=True
)

    class Meta:
        model = Course
        fields = ['id', 'title', 'price', 'teacher', 'teacher_id']


    def validate_price(self, value):
        if value <= 0:
            raise serializers.ValidationError('price must be greater than 0')
        return value







class StudentSerializer(serializers.ModelSerializer):
    course = CourseSerializer(read_only=True)
    
    course_info = serializers.SerializerMethodField()

    course_id = serializers.PrimaryKeyRelatedField(
        queryset=Course.objects.all(),
        source='course',
        write_only=True
    )

    class Meta:
        model = Student
        fields = ['id', 'name', 'age', 'course', 'course_id', 'course_info']

    def get_course_info(self, obj):
        return f"{obj.course.title} - {obj.course.teacher.name}"
    




    def validate_age(self, value):
        if value <= 10:
            raise serializers.ValidationError('age must be greater than 10')
        return value
    

    def validate(self, data):
        if len(data['name'].strip()) < 3:
            raise serializers.ValidationError('name must have more than 2 characters')
        return data
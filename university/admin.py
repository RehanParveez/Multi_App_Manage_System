from django.contrib import admin
from university.models import Instructor, Student, Enrollment, Course

# Register your models here.
admin.register(Instructor)
class InstructorAdmin(admin.ModelAdmin):
    list_display = ['name', 'phone']
    
admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['name', 'age']
    
admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['name', 'instructor']
    
admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['course', 'student', 'date']

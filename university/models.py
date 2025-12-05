from django.db import models

# Create your models here.
class Instructor(models.Model):
    name = models.CharField(max_length=50)
    phone = models.CharField(max_length=50)
    
    def __str__(self):
        return self.name
    
class Student(models.Model):
    name = models.CharField(max_length=50)
    age = models.IntegerField()
    
    def __str__(self):
        return self.name
    
class Course(models.Model):
    name = models.CharField(max_length=60)
    instructor = models.ForeignKey(Instructor, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
    
class Enrollment(models.Model):
    course = models.ForeignKey(Course, on_delete=models.CASCADE, null=True, blank=True)
    student = models.ForeignKey(Student, on_delete=models.CASCADE)
    date = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.student.name} {self.course.name}"
    
    
        
    
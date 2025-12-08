from django.shortcuts import render, get_object_or_404, redirect
from university.models import Instructor, Student, Course, Enrollment
from university.forms import InstructorForm, StudentForm, CourseForm, EnrollmentForm
from django.urls import reverse_lazy
from django.views.generic import ListView, CreateView, UpdateView, DeleteView



# Function Based Views


# Create your views here.

# Instructor Views

# def instructor_list(request):
#     instructor = Instructor.objects.all()
#     return render(request, 'university/instructor_list.html', {'instructor':instructor})


# def instructor_create(request):
#     form = InstructorForm(request.POST)
    
#     if form.is_valid():
#         form.save()
#         return redirect('instructor_list')
#     return render(request, 'university/instructor_form.html', {'form': form})


# def instructor_update(request, pk):
#     instructor = get_object_or_404(Instructor, pk=pk)
#     form = InstructorForm(request.POST, instance=instructor)
    
#     if form.is_valid():
#         form.save()
#         return redirect('instructor_list')
#     return render(request, 'university/instructor_form.html', {'form': form})
       

# def instructor_delete(request, pk):
#     instructor = get_object_or_404(Instructor, pk=pk)
#     instructor.delete()
#     return redirect('instructor_list')



# # Student Views

# def student_list(request):
#     student = Student.objects.all()
#     return render(request, 'university/student_list.html', {'student': student})


# def student_create(request):
#     form = StudentForm(request.POST)
    
#     if form.is_valid():
#         form.save()
#         return redirect('student_list')
#     return render(request, 'university/student_form.html', {'form':form})


# def student_update(request, pk):
#     student = get_object_or_404(Student, pk=pk)
#     form = StudentForm(request.POST, instance=student)
    
#     if form.is_valid():
#         form.save()
#         return redirect('student_list')
#     return render(request, 'university/student_form.html', {'form': form})

# def student_delete(request, pk):
#     student = get_object_or_404(Student, pk=pk)
#     student.delete()
#     return redirect('student_list')



# # Course Views

# def course_list(request):
#     course = Course.objects.select_related('instructor')
#     return render(request, 'university/course_list.html', {'course': course})


# def course_create(reqeust):
#     form = CourseForm(reqeust.POST)
    
#     if form.is_valid():
#         form.save()
#         return redirect('course_list')
#     return render(reqeust, 'university/course_form.html', {'form': form})


# def course_update(reqeust, pk):
#     course = get_object_or_404(Course, pk=pk)
#     form = CourseForm(reqeust.POST, instance=course)
    
#     if form.is_valid():
#         form.save()
#         return redirect('student_list')
#     return render(reqeust, 'university/course_form.html', {'form': form})


# def course_delete(request, pk):
#     course = get_object_or_404(Course, pk=pk)
#     course.delete()
#     return redirect('course_list')



# # Enrollment Views

# def enrollment_list(request):
#     enrollment = Enrollment.objects.select_related('student', 'course')
#     return render(request, 'university/enrollment_list.html', {'enrollment': enrollment})

# def enrollment_create(reqeust):
#     form = EnrollmentForm(reqeust.POST)
    
#     if form.is_valid():
#         form.save()
#         return redirect('enrollment_list')
#     return render(reqeust, 'university/enrollment_form.html', {'form': form})


# def enrollment_delete(request, pk):
#     enrollment = get_object_or_404(Enrollment, pk=pk)
#     enrollment.delete()
#     return redirect('enrollment_list')








    
# Class Based Views

class InstructorListView(ListView):
    template_name = 'university/instructor_list.html'
    model = Instructor
    context_object_name = 'instructor'
    
class InstructorCreateView(CreateView):
    template_name = 'university/instructor_form.html'
    model = Instructor
    form_class = InstructorForm
    success_url = reverse_lazy('instructor_list')
    
class InstructorUpdateView(UpdateView):
    template_name = 'university/instructor_form.html'
    model = Instructor
    form_class = InstructorForm
    success_url = reverse_lazy('instrucotr_list')
    
class InstructorDeleteView(DeleteView):
    template_name = 'university/instructor_confirm_delete.html'
    model = Instructor
    success_url = reverse_lazy('instructor_list')
    
    
    
class StudentListView(ListView):
    template_name = 'university/student_list.html'
    model = Student
    context_object_name = 'student'
    
class StudentCreateView(CreateView):
    template_name = 'university/student_form.html'
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('student_list')

class StudentUpdateView(UpdateView):
    template_name = 'university/student_form.html'
    model = Student
    form_class = StudentForm
    success_url = reverse_lazy('student_list')
    
class StudentDeleteView(DeleteView):
    template_name = 'university/student_confirm_delete.html'
    model = Instructor
    success_url = reverse_lazy('student_list')
    


class CourseListView(ListView):
    template_name = 'university/course_list.html'
    model = Course
    context_object_name = 'course'
    
class CourseCreateView(CreateView):
    template_name = 'university/course_form.html'
    model = Course
    form_class = CourseForm
    success_url = reverse_lazy('course_list')
    
class CourseUpdateView(UpdateView):
    template_name = 'university/course_form.html'
    model = Course
    form_class = CourseForm
    success_url = reverse_lazy('course_list')
    
class CourseDeleteView(DeleteView):
    template_name = 'university/course_confirm_delete.html'
    model = Course
    success_url = reverse_lazy('course_list')
    


class EnrollmentListView(ListView):
    template_name = 'university/enrollment_list.html'
    model = Enrollment
    context_object_name = 'enrollment'
    
class EnrollmentCreateView(CreateView):
    template_name = 'university/enrollment_form.html'
    model = Enrollment
    form_class = EnrollmentForm
    success_url = reverse_lazy('enrollment_list')
    
class EnrollmentUpdateView(UpdateView):
    template_name = 'university/enrollment_form.html'
    model = Enrollment
    form_class = EnrollmentForm
    success_url = reverse_lazy('enrollment_list')
    
class EnrollmentDeleteView(DeleteView):
    template_name = 'university/enrollment_confirm_delete.html'
    model = Enrollment
    success_url = reverse_lazy('enrollment_list')
    

    
    
    

    
    
    
    
    






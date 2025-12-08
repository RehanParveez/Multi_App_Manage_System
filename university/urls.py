
# Urls For FBV

# from django.urls import path
# from university.views import instructor_list, instructor_create, instructor_update, instructor_delete, student_list, student_create, student_update, student_delete, course_list, course_create, course_update, course_delete, enrollment_list, enrollment_create, enrollment_delete

# urlpatterns = [
#     path('instructor/', instructor_list, name='instructor_list'),
#     path('instructorcreate/', instructor_create, name='instructor_create'),
#     path('instructorupdate/<int:pk>/', instructor_update, name='instructor_update'),
#     path('instructordelete/<int:pk>/', instructor_delete, name='instructor_delete'),
    
#     path('student/', student_list, name='student_list'),
#     path('studentcreate/', student_create, name='student_create'),
#     path('studentupdate/<int:pk>/', student_update, name='student_update'),
#     path('studentdelete/<int:pk>/', student_delete, name='student_delete'),
    
#     path('course/', course_list, name='course_list'),
#     path('coursecreate/', course_create, name='course_create'),
#     path('courseupdate/<int:pk>/', course_update, name='course_update'),
#     path('coursedelete/<int:pk>/', course_delete, name='course_delete'),
    
#     path('enrollment/', enrollment_list, name='enrollment_list'),
#     path('enrollmentcreate/', enrollment_create, name='enrollment_create'),
#     path('enrollmentdelete/<int:pk>/', enrollment_delete, name='enrollment_delete'),
# ]






# Urls For CBV

from django.urls import path
from university.views import StudentListView, StudentCreateView, StudentUpdateView, StudentDeleteView, InstructorListView, InstructorCreateView, InstructorUpdateView, InstructorDeleteView, CourseListView, CourseCreateView, CourseUpdateView, CourseDeleteView, EnrollmentListView, EnrollmentCreateView, EnrollmentUpdateView, EnrollmentDeleteView

urlpatterns = [
    path('instructor/', InstructorListView.as_view(), name='instructor_list'),
    path('instructorcreate/', InstructorCreateView.as_view(), name='instructor_create'),
    path('instructorupdate/<int:pk>/', InstructorCreateView.as_view(), name='instructor_update'),
    path('instructorcreate/<int:pk>/', InstructorCreateView.as_view(), name='instructor_delete'),
    
    
    path('student/', StudentListView.as_view(), name='student_list'),
    path('studentcreate/', StudentCreateView.as_view(), name='student_create'),
    path('studentupdate/<int:pk>/', StudentUpdateView.as_view(), name='student_update'),
    path('studentdelete/<int:pk>/', StudentDeleteView.as_view(), name='student_delete'),
    
    
    path('course/', CourseListView.as_view(), name='course_list'),
    path('coursecreate/', CourseCreateView.as_view(), name='course_create'),
    path('courseupdate/<int:pk>/', CourseUpdateView.as_view(), name='course_update'),
    path('coursedelete/<int:pk>/', CourseDeleteView.as_view(), name='course_delete'),
    
    
    path('enrollment/', EnrollmentListView.as_view(), name='enrollment_list'),
    path('enrollmentcreate/', EnrollmentCreateView.as_view(), name='enrollment_create'),
    path('enrollmentupdate/<int:pk>/', EnrollmentUpdateView.as_view(), name='enrollment_update'),
    path('enrollmentdelete/<int:pk>/', EnrollmentDeleteView.as_view(), name='enrollment_delete'),
    
]





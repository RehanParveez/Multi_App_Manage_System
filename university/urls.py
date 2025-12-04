from django.urls import path
from university.views import instructor_list, instructor_create, instructor_update, instructor_delete, student_list, student_create, student_update, student_delete, course_list, course_create, course_update, course_delete, enrollment_list, enrollment_create, enrollment_delete

urlpatterns = [
    path('instructor/', instructor_list, name='instructor_list'),
    path('instructorcreate/', instructor_create, name='instructor_create'),
    path('instructorupdate/<int:pk>/', instructor_update, name='instructor_update'),
    path('instructordelete/<int:pk>/', instructor_delete, name='instructor_delete'),
    
    path('student/', student_list, name='student_list'),
    path('studentcreate/', student_create, name='student_create'),
    path('studentupdate/<int:pk>/', student_update, name='student_update'),
    path('studentdelete/<int:pk>/', student_delete, name='student_delete'),
    
    path('course/', course_list, name='student_list'),
    path('coursecreate/', course_create, name='course_create'),
    path('courseupdate/<int:pk>/', course_update, name='course_update'),
    path('coursedelete/<int:pk>/', course_delete, name='course_delete'),
    
    path('enrollment/', enrollment_list, name='enrollment_list'),
    path('enrollmentcreate/', enrollment_create, name='enrollment_create'),
    path('enrollmentdelete/<int:pk>/', enrollment_delete, name='enrollment_delete'),
]

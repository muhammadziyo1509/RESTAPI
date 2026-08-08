from django.urls import path
from myapp.views import StudentListAPIView,StudentListCreateAPIView,StudentDestroyAPIView,StudentRetrieveUpdateAPIView
urlpatterns = [
    path('students/',StudentListAPIView.as_view(),name='student-list'),
    path('students/create/', StudentListCreateAPIView.as_view(),name='student-crete'),
    path('students/<int:pk>/delete/',StudentDestroyAPIView.as_view(), name='student-delete'),
    path('students/<int:pk>/update/',StudentRetrieveUpdateAPIView.as_view(), name='student-update'),



]
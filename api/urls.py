from django.urls import path ,include
from . import views
from rest_framework.routers import DefaultRouter #defaultRouter automatic URL generator for ViewSets


router = DefaultRouter()
router.register('employees', views.EmployeeViewset, basename='employee') # the basename is only use in viewsets.Viewset



urlpatterns = [
    #function based views
    path('students/', views.studentsView),
    path('students/<int:pk>/', views.studentDetailView),
    

    #Class based views (used in class based views , mixins, generics )
    #now we are working with viewsets , so for that we have to create the router
    
    #path('employees/', views.Employees.as_view()),
    #path('employees/<int:pk>/', views.EmployeeDetails.as_view()),
    path('', include(router.urls)),
    
    path('blogs/', views.BlogsView.as_view()),
    path('comments/', views.CommentView.as_view()),

    path('blogs/<int:pk>/',views.BlogDetailView.as_view()),
    path('comments/<int:pk>/', views.CommentDetialView.as_view())
]

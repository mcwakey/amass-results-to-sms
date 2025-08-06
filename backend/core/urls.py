from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'school-info', views.SchoolInfoViewSet)
router.register(r'terms', views.TermViewSet)
router.register(r'classrooms', views.ClassroomViewSet)
router.register(r'subjects', views.SubjectViewSet)
router.register(r'students', views.StudentViewSet)
router.register(r'marks', views.MarkViewSet)
router.register(r'class-positions', views.ClassPositionViewSet, basename='class-positions')
router.register(r'sms-config', views.SMSConfigViewSet)
router.register(r'sms-logs', views.SMSLogViewSet)

urlpatterns = [
    path('', include(router.urls)),
    path('auth/login/', views.CustomAuthToken.as_view(), name='auth_login'),
    path('auth/logout/', views.LogoutView.as_view(), name='auth_logout'),
    path('sample-csv/<str:sample_type>/', views.SampleCSVView.as_view(), name='sample_csv'),
]

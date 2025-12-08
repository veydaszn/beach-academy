from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PeriodViewSet, TeacherTimetableViewSet

router = DefaultRouter()
router.register(r'periods', PeriodViewSet)
router.register(r'teacher-timetables', TeacherTimetableViewSet)

urlpatterns = [path('', include(router.urls))]

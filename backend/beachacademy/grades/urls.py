from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import GradeViewSet, ExamTypeViewSet, ResultSlipViewSet

router = DefaultRouter()
router.register(r'exam-types', ExamTypeViewSet)
router.register(r'grades', GradeViewSet)
router.register(r'result-slips', ResultSlipViewSet)

urlpatterns = [path('', include(router.urls))]

from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    StudentsViewSet, 
    RecommendationRequestViewSet, 
    SkillViewSet, 
    RecommendationLetterViewSet,
    LectorsViewSet
)

router = DefaultRouter()
router.register(r'students', StudentsViewSet, basename='student')
router.register(r'requests', RecommendationRequestViewSet, basename='request')
router.register(r'skills', SkillViewSet, basename='skill')
router.register(r'letters', RecommendationLetterViewSet, basename='letter')
router.register(r'lectors', LectorsViewSet, basename='lector')

urlpatterns = [
    path('', include(router.urls)),
]
from rest_framework import viewsets, permissions
from .models import Students, Lectors, Recomendations_requests, Recomendations_responses, Skills
from .serializers import (
    StudentsSerializer, LectorsSerializer, RecomendationsRequestsSerializer,
    RecomendationsResponsesSerializer, SkillsSerializer
)

class StudentsViewSet(viewsets.ModelViewSet):
    queryset = Students.objects.all()
    serializer_class = StudentsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class LectorsViewSet(viewsets.ModelViewSet):
    queryset = Lectors.objects.all()
    serializer_class = LectorsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class RecommendationRequestViewSet(viewsets.ModelViewSet):
    queryset = Recomendations_requests.objects.all()
    serializer_class = RecomendationsRequestsSerializer
    permission_classes = [permissions.IsAuthenticated]

class RecommendationLetterViewSet(viewsets.ModelViewSet):
    queryset = Recomendations_responses.objects.all()
    serializer_class = RecomendationsResponsesSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

class SkillViewSet(viewsets.ModelViewSet):
    queryset = Skills.objects.all()
    serializer_class = SkillsSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]
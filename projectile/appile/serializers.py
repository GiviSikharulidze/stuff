from rest_framework import serializers
from .models import Students, Lectors, Recomendations_requests, Recomendations_responses, Skills

class StudentsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Students
        fields = '__all__'

class LectorsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lectors
        fields = '__all__'

class RecomendationsRequestsSerializer(serializers.ModelSerializer):
    student = StudentsSerializer(read_only=True)
    lector = LectorsSerializer(read_only=True)

    class Meta:
        model = Recomendations_requests
        fields = '__all__'

class RecomendationsResponsesSerializer(serializers.ModelSerializer):
    request = RecomendationsRequestsSerializer(read_only=True)

    class Meta:
        model = Recomendations_responses
        fields = '__all__'

class SkillsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skills
        fields = '__all__'
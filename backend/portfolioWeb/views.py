from rest_framework import viewsets, status
from rest_framework.decorators import action 
from rest_framework.response import Response
from .models import Profile, Skill, Projects, Experience, Contact
from .serializers import ProfileSerializer, SkillSerializer, ProjectsSerializer, ExperienceSerializer, ContactSerializer

class ProfileViewwSet(viewsets.ReadOnlyModelViewSet):
  queryset = Profile.objects.all()
  serializer_class = ProfileSerializer


  # @action(detail=False, methods=['get'])
  def main(self, request):
    profile = self.queryset.first() #show the first profile
    if profile:
      serializer = self.get_serializer(profile)
      return Response(serializer.data)
    return Response({'detail': 'No profile found'}, status = status.HTTP_404_NOT_FOUND)


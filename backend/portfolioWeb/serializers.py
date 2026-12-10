from rest_framework import serializers
from .models import Profile, Skill, Projects, Experience, Contact


class ProfileSerializer(serializers.ModelSerializer):
  class Meta:
    model = Profile
    fields = '__all__'

class SkillSerializer(serializers.ModelSerializer):
  class Meta:
    model = Skill
    fields = '__all__'

class ProjectsSerializer(serializers.ModelSerializer):
  class Meta:
    model = Projects
    fields = '__all__'

class ExperienceSerializer(serializers.ModelSerializer):
  class Meta:
    model = Experience
    fields = '__all__'

class ContactSerializer(serializers.ModelSerializer):
  class Meta:
    model = Contact
    fields = '__all__'
from django.db import models

class Profile(models.Model):
  name = models.CharField(max_length=200)
  title = models.CharField(max_length=200)
  bio = models.TextField()
  phone = models.CharField(max_length=20, blank=True)
  email = models.EmailField()
  location = models.CharField(max_length=20, blank=True)
  github = models.URLField(blank=True)
  linkedIn = models.URLField(blank=True)
  instagram = models.URLField(blank=True)
  resume = models.FileField(upload_to='resumes/', blank=True, null=True)
  profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
  created_at =  models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)

  def __str__(self):
    return self







































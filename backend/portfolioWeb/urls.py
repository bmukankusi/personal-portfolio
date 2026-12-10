from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import ProfileViewwSet

router = DefaultRouter()
router.register(r'profile', ProfileViewwSet, basename = 'profile')

urlpatterns = [
   path('', include(router.urls))
]

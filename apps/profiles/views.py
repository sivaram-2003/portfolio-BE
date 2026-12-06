from rest_framework import generics
from rest_framework.response import Response
from .models import Profile
from .serializers import ProfileSerializer


class ProfileDetailView(generics.RetrieveAPIView):
    """Get the profile information."""
    
    serializer_class = ProfileSerializer
    
    def get_object(self):
        # Always return the first (and only) profile
        return Profile.objects.first()
    
    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        if instance is None:
            return Response({
                'detail': 'Profile not configured. Please add profile in admin panel.'
            }, status=404)
        serializer = self.get_serializer(instance)
        return Response(serializer.data)

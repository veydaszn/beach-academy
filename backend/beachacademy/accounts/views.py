from rest_framework import generics, permissions
from .serializers import RegisterSerializer, UserSerializer
from .models import User
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Beach Academy!")

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class ProfileView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        return self.request.user



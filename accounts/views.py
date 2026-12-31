from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import AllowAny

from .serializers import RegisterSerializer, UserProfileSerializer
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated

from .permissions import IsStaffUser, IsSuperUser

from rest_framework import generics
from .models import User
from .permissions import IsOwner
import logging

logger = logging.getLogger(__name__)


class RegisterView(generics.CreateAPIView):

    serializer_class = RegisterSerializer

    permission_classes = [AllowAny]

    def create(self, request, *args, **kwargs):

        serializer = self.get_serializer(data=request.data)

        serializer.is_valid(raise_exception=True)

        user = serializer.save()

        logger.info(
        "New account registered: user_id=%s",
        user.id
        )



        return Response(
            {
                "message": "Account created successfully.",
                "email": user.email,
                "username": user.username
            },
            status=status.HTTP_201_CREATED
        )

class UserDashboardView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        return Response({
            "message": "Welcome to your dashboard.",
            "email": request.user.email,
            "role": "Authenticated User"
        })


class StaffDashboardView(APIView):

    permission_classes = [IsStaffUser]

    def get(self, request):

        return Response({
            "message": "Welcome to the staff dashboard."
        })


class AdminDashboardView(APIView):

    permission_classes = [IsSuperUser]

    def get(self, request):

        return Response({
            "message": "Welcome to the administrator dashboard."
        })

class UserDetailView(generics.RetrieveUpdateAPIView):

    queryset = User.objects.all()

    serializer_class = RegisterSerializer

    permission_classes = [IsAuthenticated, IsOwner]

class UserDetailView(generics.RetrieveUpdateAPIView):

    serializer_class = UserProfileSerializer

    permission_classes = [IsAuthenticated, IsOwner]

    def get_object(self):

        return self.request.user
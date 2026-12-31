from accounts.views import UserDetailView
from accounts.views import (
    RegisterView,
    UserDashboardView,
    StaffDashboardView,
    AdminDashboardView,
)
from django.contrib import admin
from django.urls import path

from accounts.views import RegisterView

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
)

from rest_framework_simplejwt.views import (
    TokenObtainPairView,
    TokenRefreshView,
    TokenBlacklistView,
)


urlpatterns = [
    path("admin/", admin.site.urls),

    path("api/register/", RegisterView.as_view(), name="register"),

    path("api/token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),

    path("api/token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),

    path("api/logout/", TokenBlacklistView.as_view(), name="logout"),

    path("api/dashboard/", UserDashboardView.as_view()),

    path("api/staff/", StaffDashboardView.as_view()),

    path("api/admin-dashboard/", AdminDashboardView.as_view()),
    path("api/profile/", UserDetailView.as_view(), name="profile"),
]
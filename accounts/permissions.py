from rest_framework.permissions import BasePermission


class IsStaffUser(BasePermission):

    message = "You must be a staff member to access this resource."

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_staff
        )


class IsSuperUser(BasePermission):

    message = "Administrator access is required."

    def has_permission(self, request, view):

        return (
            request.user
            and request.user.is_authenticated
            and request.user.is_superuser
        )

class IsOwner(BasePermission):

    message = "You can only access your own information."

    def has_object_permission(self, request, view, obj):

        return obj == request.user
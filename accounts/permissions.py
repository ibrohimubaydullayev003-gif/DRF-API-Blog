from rest_framework.permissions import BasePermission


class AllowAnyCustom(BasePermission):

    def has_permission(self, request, view):
        return True



from rest_framework.permissions import BasePermission, SAFE_METHODS


class TicketPermission(BasePermission):

    def has_permission(self, request, view):

        if not request.user.is_authenticated:
            return False

        if request.method == 'POST':
            return not request.user.is_staff

        return True

    def has_object_permission(self, request, view, obj):

        if request.user.is_staff:
            return True

        if obj.employee != request.user:
            return False

        if request.method in SAFE_METHODS:
            return True

        return obj.status == 'Open'

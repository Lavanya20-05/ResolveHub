
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from .models import Ticket
from .serializers import TicketSerializer
from .permissions import TicketPermission


class TicketViewSet(viewsets.ModelViewSet):

    serializer_class = TicketSerializer

    permission_classes = [
        IsAuthenticated,
        TicketPermission
    ]

    def get_queryset(self):

        if self.request.user.is_staff:
            return Ticket.objects.all()

        return Ticket.objects.filter(
            employee=self.request.user
        )

    def perform_create(self, serializer):

        serializer.save(
            employee=self.request.user,
            status='Open',
            resolution_note=''
        )

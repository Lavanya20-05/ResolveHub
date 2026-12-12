
from rest_framework import serializers
from .models import Ticket


class TicketSerializer(serializers.ModelSerializer):

    employee = serializers.ReadOnlyField(
        source='employee.username'
    )

    class Meta:
        model = Ticket

        fields = [
            'id',
            'employee',
            'department',
            'title',
            'description',
            'category',
            'priority',
            'status',
            'resolution_note',
            'created_at',
            'updated_at'
        ]

        read_only_fields = [
            'id',
            'employee',
            'created_at',
            'updated_at'
        ]

    def get_fields(self):
        fields = super().get_fields()
        request = self.context.get('request')

        if not request or not request.user.is_staff:
            fields['status'].read_only = True
            fields['resolution_note'].read_only = True

        return fields

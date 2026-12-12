
from django.contrib import admin
from .models import Ticket

@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'title',
        'employee',
        'department',
        'category',
        'priority',
        'status',
        'created_at'
    )

    list_filter = (
        'status',
        'priority',
        'category',
        'department'
    )

    search_fields = (
        'title',
        'description',
        'employee__username'
    )

    readonly_fields = (
        'created_at',
        'updated_at'
    )
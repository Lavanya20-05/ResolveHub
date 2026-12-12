
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.db.models import Q

from .models import Ticket
from .forms import RegisterForm, TicketForm, TicketUpdateForm

# Employee registration
def register_view(request):

    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            messages.success(
                request, 'Account created successfully!'
            )

            return redirect('dashboard')
    else:
        form = RegisterForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )

# Employee and admin dashboard
@login_required
def dashboard(request):

    if request.user.is_staff:
        tickets = Ticket.objects.all()
    else:
        tickets = Ticket.objects.filter(
            employee=request.user
        )

    stats = {
        'total': tickets.count(),
        'open': tickets.filter(status='Open').count(),
        'in_progress': tickets.filter(
            status='In Progress'
        ).count(),
        'resolved': tickets.filter(
            status='Resolved'
        ).count(),
        'closed': tickets.filter(
            status='Closed'
        ).count(),
    }

    search = request.GET.get('search', '')
    status = request.GET.get('status', '')
    priority = request.GET.get('priority', '')

    if search:
        tickets = tickets.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search) |
            Q(employee__username__icontains=search)
        )

    if status:
        tickets = tickets.filter(status=status)

    if priority:
        tickets = tickets.filter(priority=priority)

    context = {
        'tickets': tickets,
        'stats': stats,
        'search': search,
        'selected_status': status,
        'selected_priority': priority,
        'status_choices': Ticket.STATUS_CHOICES,
        'priority_choices': Ticket.PRIORITY_CHOICES,
    }

    return render(request, 'dashboard.html', context)

# CREATE
@login_required
def create_ticket(request):

    if request.user.is_staff:
        raise PermissionDenied

    if request.method == 'POST':
        form = TicketForm(request.POST)

        if form.is_valid():
            ticket = form.save(commit=False)
            ticket.employee = request.user
            ticket.save()

            messages.success(
                request, 'Ticket created successfully!'
            )

            return redirect('dashboard')
    else:
        form = TicketForm()

    return render(
        request,
        'ticket_form.html',
        {'form': form, 'heading': 'Create Ticket'}
    )

# READ
@login_required
def ticket_detail(request, pk):

    ticket = get_object_or_404(Ticket, pk=pk)

    if not request.user.is_staff:
        if ticket.employee != request.user:
            raise PermissionDenied

    return render(
        request,
        'ticket_detail.html',
        {'ticket': ticket}
    )

# UPDATE
@login_required
def edit_ticket(request, pk):

    ticket = get_object_or_404(Ticket, pk=pk)

    if not request.user.is_staff:
        if ticket.employee != request.user:
            raise PermissionDenied

        if ticket.status != 'Open':
            raise PermissionDenied

    if request.method == 'POST':
        form = TicketForm(
            request.POST, instance=ticket
        )

        if form.is_valid():
            form.save()

            messages.success(
                request, 'Ticket updated successfully!'
            )

            return redirect('dashboard')
    else:
        form = TicketForm(instance=ticket)

    return render(
        request,
        'ticket_form.html',
        {'form': form, 'heading': 'Edit Ticket'}
    )

# DELETE
@login_required
def delete_ticket(request, pk):

    ticket = get_object_or_404(Ticket, pk=pk)

    if not request.user.is_staff:
        if ticket.employee != request.user:
            raise PermissionDenied

        if ticket.status != 'Open':
            raise PermissionDenied

    if request.method == 'POST':
        ticket.delete()

        messages.success(
            request, 'Ticket deleted successfully!'
        )

        return redirect('dashboard')

    return render(
        request,
        'ticket_confirm_delete.html',
        {'ticket': ticket}
    )

# Administrator status update
@login_required
def update_status(request, pk):

    if not request.user.is_staff:
        raise PermissionDenied

    ticket = get_object_or_404(Ticket, pk=pk)

    if request.method == 'POST':
        form = TicketUpdateForm(
            request.POST, instance=ticket
        )

        if form.is_valid():
            form.save()

            messages.success(
                request, 'Ticket status updated!'
            )

            return redirect('dashboard')
    else:
        form = TicketUpdateForm(instance=ticket)

    return render(
        request,
        'ticket_form.html',
        {'form': form, 'heading': 'Update Ticket Status'}
    )
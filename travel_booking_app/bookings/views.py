from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.crypto import get_random_string
from django.db import transaction
from .models import TravelOption, Booking
from .forms import UserRegistrationForm, ProfileForm, BookingForm, FilterForm

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. Please log in.')
            return redirect('login')
    else:
        form = UserRegistrationForm()
    return render(request, 'register.html', {'form': form})

@login_required
def profile_view(request):
    return render(request, 'profile.html')

@login_required
def profile_edit(request):
    profile = request.user.profile
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('profile_view')
    else:
        form = ProfileForm(instance=profile)
    return render(request, 'profile_edit.html', {'form': form})

def travel_list(request):
    qs = TravelOption.objects.all()
    form = FilterForm(request.GET or None)
    if form.is_valid():
        qs = form.filter_queryset(qs)
    return render(request, 'travel_list.html', {'travels': qs, 'form': form})

def travel_detail(request, pk):
    travel = get_object_or_404(TravelOption, pk=pk)
    return render(request, 'travel_detail.html', {'travel': travel})

@login_required
@transaction.atomic
def booking_create(request, pk):
    travel = get_object_or_404(TravelOption, pk=pk)
    if request.method == 'POST':
        form = BookingForm(travel, request.POST)
        if form.is_valid():
            seats = form.cleaned_data['number_of_seats']
            if travel.available_seats < seats:
                messages.error(request, 'Not enough seats available.')
                return redirect('travel_detail', pk=pk)
            booking = Booking.objects.create(
                booking_id=get_random_string(10).upper(),
                user=request.user,
                travel_option=travel,
                number_of_seats=seats,
                total_price=seats * travel.price,
                status='Confirmed'
            )
            travel.available_seats -= seats
            travel.save()
            messages.success(request, f'Booking {booking.booking_id} confirmed!')
            return redirect('booking_list')
    else:
        form = BookingForm(travel)
    return render(request, 'booking_form.html', {'form': form, 'travel': travel})

@login_required
@transaction.atomic
def booking_cancel(request, pk):
    booking = get_object_or_404(Booking, pk=pk, user=request.user)
    if booking.status != 'Cancelled':
        booking.status = 'Cancelled'
        booking.travel_option.available_seats += booking.number_of_seats
        booking.travel_option.save()
        booking.save()
        messages.success(request, 'Booking cancelled. Refunds are simulated in this demo.')
    return redirect('booking_list')

@login_required
def booking_list(request):
    bookings = Booking.objects.filter(user=request.user)
    return render(request, 'booking_list.html', {'bookings': bookings})

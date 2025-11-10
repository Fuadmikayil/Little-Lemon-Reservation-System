from django.shortcuts import render, redirect
from .forms import BookingForm
from .models import Booking

def booking_view(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('booking')  # yenidən form səhifəsinə qaytarır
    else:
        form = BookingForm()
    bookings = Booking.objects.all()
    return render(request, 'bookings/booking.html', {'form': form, 'bookings': bookings})

from django.http import JsonResponse
from django.utils.dateparse import parse_date

def booking_json(request):
    date_str = request.GET.get('date')
    bookings = Booking.objects.all()

    if date_str:
        date = parse_date(date_str)
        if date:
            bookings = bookings.filter(booking_date=date)

    data = list(bookings.values('id', 'name', 'booking_date', 'booking_time'))
    return JsonResponse(data, safe=False)

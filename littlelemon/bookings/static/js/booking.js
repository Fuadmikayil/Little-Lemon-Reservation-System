async function loadBookings(dateStr) {
  const res = await fetch(`/bookings/api/bookings/?date=${dateStr}`);
  const data = await res.json();
  const list = document.getElementById('booking-list');

  if (data.length === 0) {
    list.innerHTML = `<li>No Booking for ${dateStr}</li>`;
  } else {
    list.innerHTML = data
      .map(b => `<li>${b.name} - ${b.booking_time}</li>`)
      .join('');
  }
}

document.addEventListener('DOMContentLoaded', () => {
  const dateInput = document.getElementById('id_booking_date');
  const today = new Date().toISOString().split('T')[0];

  if (dateInput) {
    // Bugünkü tarixi avtomatik seç
    if (!dateInput.value) dateInput.value = today;

    // Əvvəlcə bugünkü rezervasiyaları yüklə
    loadBookings(dateInput.value);

    // Tarix dəyişəndə avtomatik yenilə
    dateInput.addEventListener('change', (e) => {
      loadBookings(e.target.value);
    });
  }
});

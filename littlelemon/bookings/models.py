from django.db import models

class Booking(models.Model):
    name = models.CharField(max_length=100)
    booking_date = models.DateField()
    booking_time = models.TimeField()

    def __str__(self):
        return f"{self.name} - {self.booking_date} {self.booking_time}"
    class Meta:
        unique_together = ('booking_date', 'booking_time')
        # və ya yeni Django versiyası üçün:
        # constraints = [
        #     models.UniqueConstraint(fields=['booking_date', 'booking_time'], name='unique_booking')
        # ]

from django.db import models
from    cinema.models import Screen, ShowTime

class Seat(models.Model):
    screen = models.ForeignKey(Screen, related_name="seats", on_delete=models.CASCADE)
    seat_number = models.CharField(max_length=10)
    is_reserved = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.screen.name} - {self.seat_number}"


class Reservation(models.Model):
    showtime = models.ForeignKey(ShowTime, related_name="reservations", on_delete=models.CASCADE)
    seat = models.ForeignKey(Seat, on_delete=models.CASCADE)
    user_email = models.EmailField()
    is_confirmed = models.BooleanField(default=False)
    reserved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('showtime', 'seat')

    def __str__(self):
        return f"{self.user_email} - {self.showtime.movie.title} ({self.seat.seat_number})"

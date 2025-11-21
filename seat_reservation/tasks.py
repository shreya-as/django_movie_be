from celery import shared_task
from django.core.mail import send_mail

from .models import Reservation


@shared_task
def process_payment(reservation_id):
    # Simulate payment confirmation
    print("Payment processed for reservation:", reservation_id)
    return reservation_id

@shared_task
def confirm_seat(reservation_id):
    reservation = Reservation.objects.get(id=reservation_id)
    seat = reservation.seat
    seat.is_reserved = True
    seat.save()
    print("Seat confirmed:", seat.seat_number)
    return reservation_id


@shared_task
def send_booking_confirmation_email(reservation_id, user_email, seat_number, movie_title, showtime):
    print(f"Preparing email for reservation {reservation_id}...")

    subject = f"Booking Confirmation for {movie_title}"
    message = (
        f"Dear Customer,\n\n"
        f"Your seat {seat_number} for '{movie_title}' on {showtime} "
        f"has been successfully booked.\n\n"
        f"Thank you for choosing MovieBooking!"
    )

    send_mail(
        subject,
        message,
        'noreply@moviebooking.com',
        [user_email],
        fail_silently=False,
    )

    print(f"Email sent to {user_email}")

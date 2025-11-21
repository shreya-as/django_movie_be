from django.core.cache import cache

from ..models import Seat


def get_seat_availability(showtime_id, region="default"):
    key = f"available_seats_{showtime_id}"
    seats = cache.get(key)
    
    if not seats:
        # Get all unreserved seats for the showtime's screen
        seats = list(
            Seat.objects.using(region).filter(
                screen__showtimes__id=showtime_id,
                is_reserved=False
            ).values("id", "seat_number")
        )
        cache.set(key, seats, timeout=300)  # Cache for 5 minutes
        print(f"Cache MISS: Loaded {len(seats)} seats for showtime {showtime_id}",flush=True)
    else:
        print(f"Cache HIT: Returning cached seats for showtime {showtime_id}",flush=True)

    return seats
def invalidate_seat_cache(showtime_id):
    cache.delete(f"available_seats_{showtime_id}")
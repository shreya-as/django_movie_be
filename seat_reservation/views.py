from utils.region_helpers import get_region
from .tasks import confirm_seat, process_payment, send_booking_confirmation_email
from .models import ShowTime
from rest_framework.decorators import action
from .utils.cache_helpers import get_seat_availability, invalidate_seat_cache
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView
from .models import Seat, Reservation
from .serializers import ReservationSerializer, SeatSerializer
from django.utils import timezone
from django.core.cache import cache
from celery import chain
from datetime import timedelta
from rest_framework import viewsets
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync



class SeatViewSet(viewsets.ModelViewSet):
    queryset = Seat.objects.all()
    serializer_class = SeatSerializer

    @action(detail=False, methods=['get'], url_path='available')
    def list_available(self, request, *args, **kwargs):
        showtime_id = request.query_params.get('showtime_id')
        region = get_region(request)
        if not showtime_id:
            return Response({"error": "showtime_id is required"}, status=status.HTTP_400_BAD_REQUEST)
        
        seats = get_seat_availability(showtime_id,region)
        return Response({
            "cached": cache.get(f"available_seats_{showtime_id}") is not None,
            "data": seats
        })


class ReserveSeatView(APIView):
    def post(self, request):
        showtime_id = request.data.get('showtime')
        seat_id = request.data.get('seat')
        user_email = request.data.get('user_email')
        region = get_region(request)
        if region not in ['asia', 'europe', 'america']:
            region = 'default'

        # Validate that they are provided
        if not showtime_id or not seat_id or not user_email:
            return Response({"error": "showtime, seat, and user_email are required"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            showtime = ShowTime.objects.using(region).get(id=showtime_id)
            print(showtime.screen.name,flush=True)
            seat = Seat.objects.using(region).get(id=seat_id, screen=showtime.screen)
            if seat.is_reserved:
                return Response({"error": "Seat already reserved!"}, status=status.HTTP_400_BAD_REQUEST)
            
            seat.is_reserved = True
            seat.save()
            reservation = Reservation.objects.using(region).create(
                showtime_id=showtime_id,
                seat_id=seat_id,
                user_email=user_email
            )
            invalidate_seat_cache(showtime_id)

            # Broadcast seat update via WebSocket
            channel_layer = get_channel_layer()
            print(f"Sending seat update for showtime {showtime_id}, seat {seat.id}",flush=True)
            async_to_sync(channel_layer.group_send)(
                f"showtime_{showtime_id}",
                {
                    "type": "seat_update",
                    "data": {
                        "seat_id": seat.id,
                        "seat_number": seat.seat_number,
                        "is_reserved": seat.is_reserved
                    }
                }
            )
            # Trigger background email task 
            chain(
                process_payment.s(reservation.id),
                confirm_seat.s(),
                send_booking_confirmation_email.si(
                    user_email=user_email,
                    seat_number=seat.seat_number,
                    movie_title=showtime.movie.title,
                    showtime=str(showtime.start_time)
                )
            ).apply_async()


            serializer = ReservationSerializer(reservation)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        except Seat.DoesNotExist:
            return Response({"error": "Seat not found"}, status=status.HTTP_404_NOT_FOUND)

        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)
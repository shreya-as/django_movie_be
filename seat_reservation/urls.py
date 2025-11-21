# urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ReserveSeatView, SeatViewSet

router = DefaultRouter()
router.register(r'seats', SeatViewSet)

urlpatterns = [
    path('reserve/', ReserveSeatView.as_view(), name='reserve-seat'),
    path('', include(router.urls)),
]

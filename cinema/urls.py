from rest_framework.routers import DefaultRouter
from django.urls import path, include
from .views import MovieAutocompleteView, MovieSearchView, MovieViewSet, RelatedMoviesView, TheaterViewSet, ScreenViewSet, ShowTimeViewSet, TrendingMoviesView

router = DefaultRouter()
router.register('movies', MovieViewSet)
router.register('theaters', TheaterViewSet,basename='theater')
router.register('screens', ScreenViewSet,basename='screen')
router.register('showtimes', ShowTimeViewSet,basename='showtime')

urlpatterns = [
    path('', include(router.urls)),
    path('search/', MovieSearchView.as_view(), name='movie-search'),
    path('autocomplete/', MovieAutocompleteView.as_view(), name='movie-autocomplete'),
    path('related/<int:movie_id>/', RelatedMoviesView.as_view(), name='related-movies'),
    path('trending/', TrendingMoviesView.as_view(), name='trending-movies'),

]


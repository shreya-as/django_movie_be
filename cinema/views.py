from utils.region_helpers import get_region
from django.contrib.postgres.search import SearchVector, SearchQuery, SearchRank
from rest_framework import viewsets
from .models import Movie, Theater, Screen, ShowTime
from .serializers import MovieSerializer, TheaterSerializer, ScreenSerializer, ShowTimeSerializer
from django.core.cache import cache
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .documents import MovieDocument
from rest_framework.views import APIView
from elasticsearch_dsl import Q


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer

    def list(self, request, *args, **kwargs):
        query = request.GET.get('q', '').strip()
        print(f"{query} => query", flush=True)

        region = get_region(request)
        cache_key = f"movies_all_{region}_{query}"
        movies = cache.get(cache_key)
        if movies:
            # Cache HIT
            return Response({"cached": True, "data": movies})

        # Cache MISS
        if query:
            # 🔍 Perform full-text search
            vector = (
                SearchVector('title', weight='A') +
                SearchVector('description', weight='B') +
                SearchVector('genre', weight='C')
            )
            search_query = SearchQuery(query)

            results = (
                Movie.objects.using(region)
                .annotate(rank=SearchRank(vector, search_query))
                .filter(rank__gte=0.1)
                .order_by('-rank')
            )
        else:
            # No search query → return all movies
            results = Movie.objects.using(region).all().order_by('-release_date')

        serializer = MovieSerializer(results, many=True)
        movies = serializer.data
        cache.set(cache_key, movies, timeout=600)

        return Response({"cached": False, "data": movies})

class TheaterViewSet(viewsets.ModelViewSet):
    serializer_class = TheaterSerializer

    def get_queryset(self):
        region = get_region(self.request)
        return Theater.objects.using(region).all()


class ScreenViewSet(viewsets.ModelViewSet):
    serializer_class = ScreenSerializer

    def get_queryset(self):
        region = get_region(self.request)
        return Screen.objects.using(region).all()


class ShowTimeViewSet(viewsets.ModelViewSet):
    serializer_class = ShowTimeSerializer

    def get_queryset(self):
        region = get_region(self.request)
        return ShowTime.objects.using(region).all()


class MovieSearchView(APIView):
    def get(self, request):
        query = request.GET.get('q', '').strip()
        if not query:
            # Return all movies if no search query
            results = MovieDocument.search()[:10].execute()
        else:
            # Fuzzy + multi-field search
            q = Q(
                "multi_match",
                query=query,
                fields=["title^3", "description", "genre", "director", "cast"],
                fuzziness="AUTO",
                prefix_length=1
            )
            results = MovieDocument.search().query(q)[:10].execute()

        data = [
            {
                "title": hit.title,
                "genre": hit.genre,
                "description": hit.description,
            }
            for hit in results
        ]

        return Response(data)

    

class MovieAutocompleteView(APIView):
    def get(self, request):
        query = request.GET.get("q", "")
        suggestions = (
            MovieDocument.search()
            .suggest("movie_suggest", query, completion={"field": "title_suggest"})
            .execute()
        )

        options = []
        for option in suggestions.suggest.movie_suggest[0].options:
            options.append(option._source.title)
        return Response(options)


class RelatedMoviesView(APIView):
    def get(self, request, movie_id):
        movie = Movie.objects.get(id=movie_id)
        q = Q("more_like_this", fields=["genre", "description"], like=[movie.description])
        search = MovieDocument.search().query(q)[:5]
        results = search.execute()
        data = [{"title": hit.title, "genre": hit.genre} for hit in results]
        return Response(data)

class TrendingMoviesView(APIView):
    def get(self, request):
        s = MovieDocument.search()
        s.aggs.bucket('popular_genres', 'terms', field='genre.keyword', size=5)
        response = s.execute()

        genres = [
            {"genre": b.key, "count": b.doc_count}
            for b in response.aggregations.popular_genres.buckets
        ]

        return Response(genres)

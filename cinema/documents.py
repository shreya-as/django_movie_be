from django_elasticsearch_dsl import Document, Index, fields
from django_elasticsearch_dsl.registries import registry
from cinema.models import Movie

# Define the Elasticsearch index
movie_index = Index('movies')

# Settings for the index (optional)
movie_index.settings(
    number_of_shards=1,
    number_of_replicas=0
)

@registry.register_document
class MovieDocument(Document):
    # Fields for autocomplete
    title_suggest = fields.CompletionField(attr='title') 

    class Index:
        # Name of the Elasticsearch index
        name = 'movies'

    class Django:
        model = Movie
        fields = [
            'id',
            'title',
            'genre',
            'description',
            'duration',
            'release_date',
            'rating',
        ]

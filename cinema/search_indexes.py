from haystack import indexes
from .models import Movie

class MovieIndex(indexes.SearchIndex, indexes.Indexable):
    text = indexes.EdgeNgramField(document=True, use_template=True)
    title = indexes.CharField(model_attr='title')
    description = indexes.CharField(model_attr='description', null=True)
    genre = indexes.CharField(model_attr='genre', null=True)
    release_date = indexes.DateField(model_attr='release_date', null=True)

    def get_model(self):
        return Movie

    def index_queryset(self, using=None):
        """Used when the entire index for model is updated."""
        return self.get_model().objects.all()

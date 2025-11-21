from django.db import models

class Movie(models.Model):
    title = models.CharField(max_length=255, db_index=True)
    genre = models.CharField(max_length=100)
    description = models.TextField(null=True, blank=True)
    duration = models.PositiveIntegerField(help_text="Duration in minutes")
    release_date = models.DateField()
    rating = models.DecimalField(max_digits=3, decimal_places=1, null=True, blank=True)

    def __str__(self):
        return f"{self.title} ({self.genre})"


class Theater(models.Model):
    name = models.CharField(max_length=255)
    location = models.CharField(max_length=255, db_index=True)
    total_screens = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"{self.name} - {self.location}"


class Screen(models.Model):
    theater = models.ForeignKey(Theater, related_name="screens", on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    total_seats = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.theater.name} - {self.name}"


class ShowTime(models.Model):
    screen = models.ForeignKey(Screen, related_name="showtimes", on_delete=models.CASCADE)
    movie = models.ForeignKey(Movie, related_name="movie", on_delete=models.CASCADE)
    start_time = models.DateTimeField(db_index=True)
    price = models.DecimalField(max_digits=6, decimal_places=2)

    class Meta:
        unique_together = ('screen', 'start_time')  # Prevent overlapping shows
        indexes = [
            models.Index(fields=['start_time']),
            models.Index(fields=['movie']),
        ]

    def __str__(self):
        return f"{self.movie.title} @ {self.start_time.strftime('%Y-%m-%d %H:%M')}"

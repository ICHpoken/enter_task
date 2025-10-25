from django.db import models
from ckeditor.fields import RichTextField

class Place(models.Model):
    title = models.CharField(max_length=200)
    description_short = RichTextField()
    description_long = RichTextField()
    latitude = models.FloatField()
    longitude = models.FloatField()

    def __str__(self):
        return self.title


class PlaceImage(models.Model):
    place = models.ForeignKey(
        Place,
        related_name='images',
        on_delete=models.CASCADE
    )
    image = models.ImageField(upload_to='places')
    position = models.PositiveIntegerField(default=0)

    def __str__(self):
        return f"{self.position} — {self.place.title}"

    class Meta:
        ordering = ['position']  










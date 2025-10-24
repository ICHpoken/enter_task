from django.shortcuts import render
from django.core.serializers.json import DjangoJSONEncoder
from django.http import JsonResponse, HttpResponse
from app.models import Place
import json

def index(request):
    features = []
    for place in Place.objects.all():
        features.append({
            "type": "Feature",
            "geometry": {
                "type": "Point",
                "coordinates": [place.longitude, place.latitude]
            },
            "properties": {
                "title": place.title,
                "placeId": place.id,
                "detailsUrl": f"/places/{place.id}/json/"
            }
        })
    geojson = {"type": "FeatureCollection", "features": features}

    return render(request, 'index/index.html', {
        'places_json': json.dumps(geojson, cls=DjangoJSONEncoder)
    })


from django.http import JsonResponse
from app.models import Place

def place_detail_json(request, place_id):
    try:
        place = Place.objects.get(id=place_id)
    except Place.DoesNotExist:
        return JsonResponse({'error': 'Place not found'}, status=404)

    data = {
        "title": place.title,
        "description_short": place.description_short or "",
        "description_long": place.description_long or "",
        "imgs": [img.image.url for img in place.images.all()],  # вот здесь исправлено
        "coordinates": {
            "lng": float(place.longitude),
            "lat": float(place.latitude)
        }
    }


    return JsonResponse(data)


def place_name(request, place_id):
    try:
        place = Place.objects.get(id=place_id)
    except Place.DoesNotExist:
        return HttpResponse("Place not found", status=404)

    return HttpResponse(place.title, content_type="text/plain; charset=utf-8")

from django.urls import path
from .views import index, place_detail_json, place_name

urlpatterns = [
    path('', index, name='index'),
    path('places/<int:place_id>/json/', place_detail_json, name='place_detail_json'),
    path('places/<int:place_id>/', place_name, name='place_name'),
]

import os
import django
import json
import requests
from urllib.parse import urlparse

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'entertask.settings')
django.setup()

from app.models import Place, PlaceImage

folder = 'frontend/places'
media_folder = os.path.join('media', 'places')
os.makedirs(media_folder, exist_ok=True)

for filename in os.listdir(folder):
    if not filename.endswith('.json'):
        continue

    with open(os.path.join(folder, filename), encoding='utf-8') as f:
        data = json.load(f)

    title = data['title']

    place, created = Place.objects.get_or_create(
        title=title,
        defaults={
            'description_short': data.get('description_short', ''),
            'description_long': data.get('description_long', ''),
            'latitude': float(data['coordinates']['lat']),
            'longitude': float(data['coordinates']['lng']),
        }
    )

    if created:
        print(f"Создано место: {title}")
    else:
        print(f"Место уже существует: {title}")

    img_urls = data.get('imgs', [])
    for img_url in img_urls:
        parsed_url = urlparse(img_url)
        filename = os.path.basename(parsed_url.path)

        # Проверяем, есть ли уже такая картинка у места по имени файла
        if PlaceImage.objects.filter(place=place, image=f'places/{filename}').exists():
            continue

        try:
            response = requests.get(img_url)
            response.raise_for_status()
        except Exception as e:
            print(f"Не удалось скачать {img_url}: {e}")
            continue

        image_path = os.path.join(media_folder, filename)
        with open(image_path, 'wb') as f:
            f.write(response.content)

        PlaceImage.objects.create(
            place=place,
            image=f'places/{filename}'  # сохраняем в FileField
        )

    print(f"Обработано место: {title}")

print("Импорт завершён.")

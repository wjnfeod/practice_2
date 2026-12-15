import requests
from django.shortcuts import render


def dog_list(request):
    url = "https://dog.ceo/api/breeds/list/all"

    response = requests.get(url)
    data = response.json()

    breeds = data["message"]

    search = request.GET.get("breeds", "")

    dog_images = {}
    error_message = ""

    if search:
        selected_breeds = search.lower().split(",")

        for breed in selected_breeds:
            breed = breed.strip()

            if breed in breeds:
                image_url = f"https://dog.ceo/api/breed/{breed}/images/random/3"

                image_response = requests.get(image_url)
                image_data = image_response.json()

                if image_data["status"] == "success":
                    dog_images[breed] = image_data["message"]

            else:
                error_message += f"Порода {breed} не найдена. "

    context = {
        "breeds": breeds,
        "dog_images": dog_images,
        "search": search,
        "error_message": error_message,
    }

    return render(request, "dogs/index.html", context)

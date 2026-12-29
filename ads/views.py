from django.http import HttpResponse
from .models import Advertisement


def all_ads(request):
    ads = Advertisement.objects.all().order_by('-published_at')

    if not ads:
        return HttpResponse(
            "Объявлений пока нет",
            content_type="text/plain; charset=utf-8"
        )

    result = []

    for ad in ads:
        status = "Продано" if ad.is_sold else "Актуально"
        result.append(f"{ad.title} | {ad.price} сом | {status}")

    return HttpResponse(
        "\n".join(result),
        content_type="text/plain; charset=utf-8"
    )


def active_ads(request):
    ads = Advertisement.objects.filter(is_sold=False).order_by('-published_at')

    if not ads:
        return HttpResponse(
            "Актуальных объявлений пока нет",
            content_type="text/plain; charset=utf-8"
        )

    result = []

    for ad in ads:
        result.append(f"{ad.title} | {ad.price} сом | Актуально")

    return HttpResponse(
        "\n".join(result),
        content_type="text/plain; charset=utf-8"
    )

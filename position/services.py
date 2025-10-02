from django.db import models
from position.models import Position


class PositionService:
    @staticmethod
    def search_position(keyword):
        if not keyword:
            return Position.objects.all()

        return Position.objects.filter(
            models.Q(name__icontains=keyword)
        )
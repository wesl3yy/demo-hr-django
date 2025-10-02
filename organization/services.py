from django.db import models
from organization.models import Organization


class OrganizationService:
    @staticmethod
    def search_organizations(keyword):
        if not keyword:
            return Organization.objects.all()

        return Organization.objects.filter(
            models.Q(name__icontains=keyword) |
            models.Q(description__icontains=keyword)
        )

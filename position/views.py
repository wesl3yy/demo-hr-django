from django.views import View
from django.http import JsonResponse

from position.serializers import PositionSerializer
from position.services import PositionService
from utils import filter_allowed_fields, paginate
from utils.rate_limiter import rate_limit


# Create your views here.
class PositionViews(View):
    @filter_allowed_fields("position")
    def serialize(self, results):
        return [PositionSerializer(org).to_dict() for org in results]

    @rate_limit(max_requests=10, window_seconds=60)
    def get(self, request, *args, **kwargs):
        keyword = request.GET.get("keyword", "").strip()
        page = int(request.GET.get("page", 1))
        page_size = int(request.GET.get("page_size", 10))

        qs = PositionService.search_position(keyword)

        paginated, total, page, page_size = paginate(qs, page, page_size)

        data = self.serialize(paginated)

        return JsonResponse({
            "total": total,
            "page": page,
            "page_size": page_size,
            "results": data
        })
from django.shortcuts import render
from django.db.models import Avg
from django.views import View

from cloth.models import Purchase


class ClothListView(View):
    def get(self, request):
        purchase = (
            Purchase.objects
            .select_related("cloth", "buyer")
            .annotate(product_avg_grade=Avg("cloth__purchases__reviews__grade"))
        )
        return render(request, "cloth_list.html", {"purchase": purchase})
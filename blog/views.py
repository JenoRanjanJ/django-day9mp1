from django.views.generic import ListView, DetailView
from django.db.models import Q
from .models import Post, Category

class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "posts"
    paginate_by = 5

    def get_queryset(self):
        qs = super().get_queryset().select_related("category")
        q = self.request.GET.get("q", "").strip()
        category = self.request.GET.get("category", "").strip()

        if q:
            qs = qs.filter(Q(title__icontains=q) | Q(content__icontains=q))
        if category:
            # filter by category name
            qs = qs.filter(category__name__iexact=category)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # pass categories to show filter options
        context["categories"] = Category.objects.all()
        # persist current query values
        context["current_q"] = self.request.GET.get("q", "")
        context["current_category"] = self.request.GET.get("category", "")
        return context


class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

from .data import POSTS
from .models import Post

def blog_info(request):
    # TUDO Пока у Post поля is_published , поэтому считаем по всем
    total_posts = Post.objects.filter(status=Post.Status.PUBLISHED).count()
    return {
        "site_name": "Межпространственный блог",
        "published_count": total_posts,
    }
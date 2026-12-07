"""
URL configuration for config project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from blog import views
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.index, name="home" ),
    path("posts/", views.post_list, name="post_list"),
    # Два маршрута - один останеться
    path("post/<int:post_id>/", views.post_detail, name="post_detail"),
    path("post/by-slug/<slug:post_slug>/", views.post_detail, name="post_detail_by_slug"),

    # Маршрут для обновления ОДНОЙ карточки через AJAX HTMX
        path("posts/card/<slug:post_slug>/", views.post_card_fragment, name="post_card_fragment"),

    # Эксперементы с чачсами
    # path("clock/", views.clock_views, name="clock"),
    # path("clock/fragment/", views.clock_fragment, name="clock_fragment"),

    
    
    # path("search/", views.search_experiment, name="post_search"),
    path("lab/filters/", views.lab_filters, name="lab_filters"),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

"""
Конвертеры в Django URL
- <int:pk> - целое число
- <str:username> - строка
- <slug:slug> - строка, содержащая только буквы, цифры, подчеркивания или дефисы
- <uuid:uuid> - UUID вроде '550e8400-e29b-41d4-a716-446655440000'
- <path:path> - строка, представляющая путь, включая символы '/' вроде 'some/path/to/file'
"""
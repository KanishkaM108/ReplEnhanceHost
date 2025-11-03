from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    # App routes (namespaced)
    path('', include(('main.urls', 'main'), namespace='main')),
]

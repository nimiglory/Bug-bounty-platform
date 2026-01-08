
from django.urls import path, include
from django.contrib import admin

urlpatterns = [
    path('admin/', admin.site.urls),
     path('api/auth/', include('bugbee.urls')),
     path('api/bugs/', include('bugbee.api_urls')),

    # path('api/', include('bugbee.api_urls')),
    #  path('api/', include('bugbee.urls')),
]


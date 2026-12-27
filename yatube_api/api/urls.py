from django.urls import include, path
from rest_framework import routers

from .views import GroupViewSet

router_v1 = routers.DefaultRouter()

router_v1.register(r'groups', GroupViewSet, basename='groups')

urlpatterns_v1 = [
    path('', include(router_v1.urls)),
    path('', include('djoser.urls.jwt')),
]

urlpatterns = [
    path('v1/', include(urlpatterns_v1)),
]

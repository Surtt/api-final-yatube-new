from posts.models import Group
from rest_framework import permissions, viewsets

from .serializers import GroupSerializer


class GroupViewSet(viewsets.ReadOnlyModelViewSet):
    """ViewSet for managing groups."""

    queryset = Group.objects.all()
    serializer_class = GroupSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

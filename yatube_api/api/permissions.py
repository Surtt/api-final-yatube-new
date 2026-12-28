from rest_framework import permissions


class IsAuthenticatedAuthorOrReadOnly(permissions.IsAuthenticatedOrReadOnly):
    """Allow anyone to read, but only the author to edit."""

    def has_object_permission(self, request, view, publication):
        return (
            request.method in permissions.SAFE_METHODS
            or publication.author == request.user
        )

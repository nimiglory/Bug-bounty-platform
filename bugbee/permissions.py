from rest_framework import permissions

class IsResearcher(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user and 
            request.user.is_authenticated and 
            request.user.role == 'researcher'
        )

class IsAdmin(permissions.BasePermission):
    def has_permission(self, request, view):
        return bool(
            request.user and 
            request.user.is_authenticated and 
            request.user.role == 'admin'
        )
def get_permissions(self):
    if self.action == 'create':
        return [IsResearcher()]
    elif self.action in ['update', 'partial_update', 'destroy']:
        return [IsAdmin()]
    return [permissions.IsAuthenticated()]

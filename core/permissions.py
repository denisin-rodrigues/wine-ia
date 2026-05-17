from django.core.exceptions import PermissionDenied

class IsSchoolAdminMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'school_admin':
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

class IsStudentMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'student':
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

class IsPlatformAdminMixin:
    def dispatch(self, request, *args, **kwargs):
        if not request.user.is_authenticated or request.user.role != 'platform_admin':
            raise PermissionDenied
        return super().dispatch(request, *args, **kwargs)

class BelongsToSchoolMixin:
    """
    Ensures the object being accessed belongs to request.current_school.
    Usually used with UpdateView/DeleteView/DetailView.
    """
    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if getattr(obj, 'school', None) != getattr(self.request, 'current_school', None):
            raise PermissionDenied
        return obj

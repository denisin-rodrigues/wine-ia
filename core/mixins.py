class TenantQuerySetMixin:
    """
    Mixin for class-based views that automatically filters querysets by request.current_school.
    Must be inherited by all views that access tenant-specific data.
    """
    tenant_filter_field = 'school'

    def get_queryset(self):
        qs = super().get_queryset()
        if getattr(self.request, 'current_school', None):
            filter_kwargs = {self.tenant_filter_field: self.request.current_school}
            return qs.filter(**filter_kwargs)
        return qs

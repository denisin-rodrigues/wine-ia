class TenantMiddleware:
    """
    Middleware to inject request.current_school based on the authenticated user.
    - school_admin: school linked directly to the user profile.
    - student: school derived from session (active_school_id).
    - platform_admin: cross-tenant access (request.current_school = None).
    """
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.current_school = None
        if hasattr(request, 'user') and request.user.is_authenticated:
            if request.user.role == 'school_admin':
                if hasattr(request.user, 'school_profile'):
                    request.current_school = request.user.school_profile.school
            elif request.user.role == 'student':
                school_id = request.session.get('active_school_id')
                if school_id:
                    # We avoid direct DB import at module level to prevent circular imports,
                    # but since middleware runs per request, we can import inside.
                    from schools.models import School
                    try:
                        request.current_school = School.objects.get(id=school_id)
                    except School.DoesNotExist:
                        pass
        return self.get_response(request)

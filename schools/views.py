from django.views.generic import TemplateView, ListView, FormView, View
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib.auth import get_user_model
from django.contrib import messages
from core.permissions import IsSchoolAdminMixin
from enrollments.models import Enrollment
from .forms import EnrollStudentForm
from billing.models import Subscription, TokenUsageLog
from django.db.models import Sum
from django.utils import timezone

User = get_user_model()

class SchoolDashboardView(IsSchoolAdminMixin, TemplateView):
    template_name = 'schools/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        school = self.request.current_school
        
        # Simple stats fetching
        context['total_courses'] = school.courses.count()
        context['total_agents'] = sum(course.agents.count() for course in school.courses.all())
        context['total_students'] = school.enrollments.filter(is_active=True).values('student').distinct().count()
        
        subscription = Subscription.objects.filter(school=school, status='active').first()
        context['subscription'] = subscription
        if subscription:
            current_month = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            usage = TokenUsageLog.objects.filter(
                school=school, 
                created_at__gte=current_month
            ).aggregate(total=Sum('tokens_used'))['total'] or 0
            context['token_usage'] = usage
            if subscription.plan.token_limit > 0:
                context['usage_percentage'] = min(int((usage / subscription.plan.token_limit) * 100), 100)
            else:
                context['usage_percentage'] = 0

        return context

class StudentListView(IsSchoolAdminMixin, ListView):
    model = Enrollment
    template_name = 'schools/student_list.html'
    context_object_name = 'enrollments'

    def get_queryset(self):
        return Enrollment.objects.filter(school=self.request.current_school).select_related('student', 'course')

class EnrollStudentView(IsSchoolAdminMixin, FormView):
    template_name = 'schools/student_enroll.html'
    form_class = EnrollStudentForm
    success_url = reverse_lazy('schools:student_list')

    def get_form_kwargs(self):
        kwargs = super().get_form_kwargs()
        kwargs['school'] = self.request.current_school
        return kwargs

    def form_valid(self, form):
        email = form.cleaned_data['email']
        course = form.cleaned_data['course']
        school = self.request.current_school

        # Get or create user
        user, created = User.objects.get_or_create(
            email=email,
            defaults={'role': 'student'}
        )
        if created:
            # Set an unusable password initially or a default one
            user.set_unusable_password()
            user.save()

        # Create or update enrollment
        enrollment, enc_created = Enrollment.objects.get_or_create(
            student=user,
            course=course,
            school=school,
            defaults={'is_active': True}
        )
        if not enc_created and not enrollment.is_active:
            enrollment.is_active = True
            enrollment.save()

        messages.success(self.request, f"Aluno {email} matriculado no curso {course.name}.")
        return super().form_valid(form)

class UnenrollStudentView(IsSchoolAdminMixin, View):
    def post(self, request, pk, *args, **kwargs):
        enrollment = get_object_or_404(Enrollment, pk=pk, school=request.current_school)
        enrollment.is_active = False
        enrollment.save()
        messages.success(request, f"Matrícula de {enrollment.student.email} inativada com sucesso.")
        return redirect('schools:student_list')



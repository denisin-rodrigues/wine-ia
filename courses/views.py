from django.views.generic import ListView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy, reverse
from django.shortcuts import get_object_or_404
from .models import Course, CourseMaterial
from .forms import CourseMaterialForm
from core.permissions import IsSchoolAdminMixin
from core.mixins import TenantQuerySetMixin

class CourseListView(IsSchoolAdminMixin, TenantQuerySetMixin, ListView):
    model = Course
    template_name = 'schools/course_list.html'
    context_object_name = 'courses'

class CourseCreateView(IsSchoolAdminMixin, CreateView):
    model = Course
    template_name = 'schools/course_form.html'
    fields = ['name', 'description']
    success_url = reverse_lazy('schools:courses:list')

    def form_valid(self, form):
        form.instance.school = self.request.current_school
        return super().form_valid(form)

class CourseUpdateView(IsSchoolAdminMixin, TenantQuerySetMixin, UpdateView):
    model = Course
    template_name = 'schools/course_form.html'
    fields = ['name', 'description', 'is_active']
    success_url = reverse_lazy('schools:courses:list')

class CourseDeleteView(IsSchoolAdminMixin, TenantQuerySetMixin, DeleteView):
    model = Course
    template_name = 'schools/course_confirm_delete.html'
    success_url = reverse_lazy('schools:courses:list')

class MaterialCreateView(IsSchoolAdminMixin, CreateView):
    model = CourseMaterial
    form_class = CourseMaterialForm
    template_name = 'schools/material_form.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Ensure the course belongs to the current school
        course_id = self.kwargs.get('course_id')
        context['course'] = get_object_or_404(Course, id=course_id, school=self.request.current_school)
        return context

    def form_valid(self, form):
        course_id = self.kwargs.get('course_id')
        course = get_object_or_404(Course, id=course_id, school=self.request.current_school)
        form.instance.course = course
        return super().form_valid(form)

    def get_success_url(self):
        # Redirect back to the course update view
        return reverse('schools:courses:update', kwargs={'pk': self.kwargs.get('course_id')})



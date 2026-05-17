from django.shortcuts import render, redirect
from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import FormView
from django.urls import reverse_lazy
from django.contrib.auth import login
from .forms import SchoolRegistrationForm

class CustomLoginView(LoginView):
    template_name = 'accounts/login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        user = self.request.user
        if user.role == 'platform_admin':
            return reverse_lazy('platform:dashboard')
        elif user.role == 'school_admin':
            return reverse_lazy('schools:dashboard')
        elif user.role == 'student':
            return reverse_lazy('chats:dashboard')
        return '/'

class SchoolRegisterView(FormView):
    template_name = 'accounts/register_school.html'
    form_class = SchoolRegistrationForm
    success_url = reverse_lazy('schools:dashboard')

    def form_valid(self, form):
        user = form.save()
        login(self.request, user)
        return super().form_valid(form)

def custom_logout(request):
    from django.contrib.auth import logout
    logout(request)
    return redirect('web:landing')

class ProfileView(FormView):
    template_name = 'accounts/profile.html'
    form_class = None  # We handle the form manually

    def get(self, request, *args, **kwargs):
        return render(request, self.template_name)

    def post(self, request, *args, **kwargs):
        user = request.user
        user.first_name = request.POST.get('first_name', '').strip()
        user.last_name = request.POST.get('last_name', '').strip()
        user.save()
        from django.contrib import messages
        messages.success(request, 'Perfil atualizado com sucesso!')
        return redirect('accounts:profile')




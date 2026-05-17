from django.views.generic import ListView, CreateView, UpdateView, DeleteView, View
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse_lazy
from django.contrib import messages
from .models import Agent, DocumentChunk
from django.urls import reverse_lazy
from .models import Agent
from courses.models import Course
from core.permissions import IsSchoolAdminMixin
from core.mixins import TenantQuerySetMixin

class AgentListView(IsSchoolAdminMixin, TenantQuerySetMixin, ListView):
    model = Agent
    tenant_filter_field = 'course__school'
    template_name = 'schools/agent_list.html'
    context_object_name = 'agents'

class AgentCreateView(IsSchoolAdminMixin, CreateView):
    model = Agent
    template_name = 'schools/agent_form.html'
    fields = ['course', 'name', 'communication_style', 'system_prompt']
    success_url = reverse_lazy('schools:agents:list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Only allow selecting courses from the current school
        form.fields['course'].queryset = Course.objects.filter(school=self.request.current_school)
        return form

class AgentUpdateView(IsSchoolAdminMixin, TenantQuerySetMixin, UpdateView):
    model = Agent
    tenant_filter_field = 'course__school'
    template_name = 'schools/agent_form.html'
    fields = ['course', 'name', 'communication_style', 'system_prompt']
    success_url = reverse_lazy('schools:agents:list')

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        # Only allow selecting courses from the current school
        form.fields['course'].queryset = Course.objects.filter(school=self.request.current_school)
        return form

class AgentDeleteView(IsSchoolAdminMixin, TenantQuerySetMixin, DeleteView):
    model = Agent
    tenant_filter_field = 'course__school'
    template_name = 'schools/agent_confirm_delete.html'
    success_url = reverse_lazy('schools:agents:list')

class AgentTrainView(IsSchoolAdminMixin, View):
    def post(self, request, pk, *args, **kwargs):
        agent = get_object_or_404(Agent, pk=pk, course__school=request.current_school)
        course = agent.course
        materials = course.materials.all()

        if not materials.exists():
            messages.error(request, "O curso vinculado não possui materiais para treinar o agente.")
            return redirect('schools:agents:list')

        # Clear existing chunks for this agent
        agent.document_chunks.all().delete()

        try:
            from .services.document_processor import process_file, split_text
            from .services.vector_store import create_or_update_vector_store

            all_chunks_text = []

            for material in materials:
                text = process_file(material.file.path)
                if text:
                    chunks = split_text(text)
                    for chunk in chunks:
                        all_chunks_text.append(chunk)
                        DocumentChunk.objects.create(
                            agent=agent,
                            content=chunk,
                            source_document=material.title
                        )
            
            # Create FAISS vector store
            index_path = create_or_update_vector_store(course, all_chunks_text)

            if index_path:
                agent.faiss_index_path = index_path
                agent.is_trained = True
                agent.save()
                messages.success(request, f"Agente '{agent.name}' treinado com sucesso! {len(all_chunks_text)} chunks processados.")
            else:
                messages.error(request, "Falha ao criar o índice vetorial.")

        except Exception as e:
            messages.error(request, f"Erro ao treinar agente: {e}")

        return redirect('schools:agents:list')



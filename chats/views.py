from django.views.generic import TemplateView, View, DetailView
from django.shortcuts import redirect, get_object_or_404
from django.http import JsonResponse
import json
from core.permissions import IsStudentMixin
from enrollments.models import Enrollment
from agents.models import Agent
from .models import ChatSession, Message, MessageFeedback
from billing.models import TokenUsageLog, Subscription
from .services.rag_pipeline import run_rag
from django.db.models import Sum
from django.utils import timezone

class StudentDashboardView(IsStudentMixin, TemplateView):
    template_name = 'chats/student_dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        # Fetch active enrollments for the student
        enrollments = Enrollment.objects.filter(student=self.request.user, is_active=True).select_related('course', 'school')
        
        # We need to show the courses and the agents available
        # Each course can have one or more agents
        context['enrollments'] = enrollments
        return context

class ChatSessionCreateView(IsStudentMixin, View):
    def post(self, request, agent_id, *args, **kwargs):
        agent = get_object_or_404(Agent, pk=agent_id, is_trained=True)
        # Verify enrollment
        if not Enrollment.objects.filter(student=request.user, course=agent.course, is_active=True).exists():
            return redirect('chats:dashboard')

        # Create session
        session = ChatSession.objects.create(
            student=request.user,
            agent=agent
        )
        return redirect('chats:room', pk=session.pk)

class ChatRoomView(IsStudentMixin, DetailView):
    model = ChatSession
    template_name = 'chats/room.html'
    context_object_name = 'session'

    def get_queryset(self):
        return ChatSession.objects.filter(student=self.request.user)

class SendMessageAPI(IsStudentMixin, View):
    def post(self, request, *args, **kwargs):
        try:
            data = json.loads(request.body)
            session_id = data.get('session_id')
            user_message = data.get('message')

            if not session_id or not user_message:
                return JsonResponse({"error": "Missing parameters"}, status=400)

            session = get_object_or_404(ChatSession, id=session_id, student=request.user)
            agent = session.agent
            school = agent.course.school

            # Billing Check
            subscription = Subscription.objects.filter(school=school, status='active').first()
            if not subscription:
                return JsonResponse({"error": "A escola não possui um plano ativo."}, status=403)
            
            # Check monthly usage
            current_month = timezone.now().replace(day=1, hour=0, minute=0, second=0, microsecond=0)
            usage = TokenUsageLog.objects.filter(
                school=school, 
                created_at__gte=current_month
            ).aggregate(total=Sum('tokens_used'))['total'] or 0

            if usage >= subscription.plan.token_limit:
                return JsonResponse({
                    "answer": "Desculpe, a escola atingiu o limite de uso de inteligência artificial neste mês. Por favor, contate o administrador.",
                    "message_id": None
                })

            # Save user message
            Message.objects.create(
                session=session,
                role='user',
                content=user_message,
                tokens_used=0 # Approximation, not strictly needed for user
            )

            # Build chat history for RAG
            history = list(session.messages.all().order_by('created_at').values('role', 'content'))
            
            # Run RAG
            try:
                result = run_rag(
                    question=user_message,
                    system_prompt=agent.system_prompt or "Você é um assistente prestativo.",
                    faiss_index_path=agent.faiss_index_path,
                    chat_history=history[:-1] # Exclude the user message we just added
                )
                answer = result['answer']
                tokens = result['tokens']
            except Exception as e:
                return JsonResponse({"error": f"RAG Pipeline Error: {str(e)}"}, status=500)

            # Save agent message
            ai_msg = Message.objects.create(
                session=session,
                role='agent',
                content=answer,
                tokens_used=tokens
            )

            # Log tokens for billing
            TokenUsageLog.objects.create(
                school=agent.course.school,
                tokens_used=tokens,
                session=session
            )

            return JsonResponse({
                "answer": answer,
                "message_id": ai_msg.id
            })
            
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)


class FeedbackAPI(IsStudentMixin, View):
    def post(self, request, *args, **kwargs):
        return JsonResponse({"status": "pending"})


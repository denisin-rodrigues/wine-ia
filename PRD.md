# PRD — Wine IA

> **Versão**: 2.0  
> **Data**: 01/05/2026  
> **Status**: Aprovado para Desenvolvimento  
> **Autor**: Denilson Rodrigues (Arquiteto de Software Sênior)  
> **Stack**: Python 3.12+ · Django 6.0 · SQLite · LangChain · LangGraph · OpenAI

---

## 1. Visão Geral do Produto

### 1.1 Problema

Infoprodutores e escolas de cursos online enfrentam um gargalo crítico: **mentoria personalizada não escala**. A relação 1:1 entre professor e aluno é financeiramente inviável para bases acima de 50 alunos, gerando:

- Queda de retenção por falta de suporte individualizado
- Sobrecarga operacional do professor/mentor
- Experiência genérica e impessoal para o aluno
- Perda de receita por churn elevado

### 1.2 Solução

**Wine IA** é uma plataforma SaaS multi-tenant que permite escolas e infoprodutores criarem **agentes de IA personalizados por curso**, treinados com:

- Conteúdo específico do curso (ementa, materiais PDF/MD) via **RAG**
- Personalidade e estilo de comunicação do professor (system prompt customizado)
- Comportamento esperado e diretrizes pedagógicas

Os agentes atuam como **mentores virtuais 24/7**, respondendo dúvidas dos alunos com contexto preciso do curso e mantendo o estilo único de cada professor.

### 1.3 Público-Alvo

| Segmento | Descrição | Dor Principal |
|----------|-----------|---------------|
| **Infoprodutores** | Criadores de cursos online com 100+ alunos | Não conseguem dar suporte individual |
| **Escolas digitais** | Plataformas de educação com múltiplos cursos | Custo alto de equipe de suporte |
| **Alunos** | Consumidores de cursos online | Falta de acesso rápido a mentoria qualificada |

### 1.4 Proposta de Valor

- **Para escolas**: Mentoria escalável sem aumento de custo operacional; diferencial competitivo
- **Para alunos**: Acesso 24/7 a um mentor que conhece o curso profundamente e comunica como o professor
- **Para o mercado**: Primeira plataforma brasileira de agentes de IA educacionais white-label com RAG por curso

---

## 2. Objetivos e Métricas de Sucesso

### 2.1 Objetivos Estratégicos

| Objetivo | Meta | Prazo |
|----------|------|-------|
| Lançamento do MVP funcional | Feature-complete | 8 semanas |
| Escolas cadastradas | 50 | 1º trimestre pós-launch |
| Alunos ativos na plataforma | 2.000 | 1º trimestre pós-launch |
| Retenção mensal de alunos | ≥ 70% | Contínuo |
| NPS dos alunos | ≥ 40 | 6 meses pós-launch |

### 2.2 KPIs Mensuráveis

| KPI | Fórmula | Frequência |
|-----|---------|------------|
| Escolas ativas | Escolas com ≥1 agente criado e ≥1 aluno ativo | Semanal |
| Taxa de engajamento | Alunos que iniciaram ≥1 chat / Total de alunos | Semanal |
| Chats por aluno/semana | Total chats iniciados / Alunos ativos | Semanal |
| Consumo médio de tokens | Tokens consumidos / Total de mensagens | Diário |
| Churn rate de escolas | Escolas canceladas / Total ativas | Mensal |
| Tempo médio de resposta do agente | Média de latência das respostas | Diário |
| Taxa de satisfação do chat | Feedbacks positivos / Total feedbacks | Semanal |

---

## 3. Personas e Casos de Uso

### 3.1 Persona: School Admin (Administrador Escolar)

**Perfil**: Infoprodutor ou gestor de escola digital. Idade 28-50. Familiarizado com ferramentas online mas não necessariamente técnico.

**User Stories**:

| ID | User Story | Critério de Aceite |
|----|------------|-------------------|
| SA-01 | Como school_admin, quero cadastrar minha escola na plataforma para começar a criar agentes | Formulário com nome, email, CNPJ opcional. Redirecionamento para dashboard da escola |
| SA-02 | Como school_admin, quero criar cursos vinculados à minha escola | CRUD completo de cursos com nome, ementa, descrição, link de compra |
| SA-03 | Como school_admin, quero criar um agente de IA para cada curso, definindo personalidade e estilo | Formulário com system_prompt, communication_style, nome do agente |
| SA-04 | Como school_admin, quero fazer upload de PDFs e arquivos MD para treinar o agente | Upload múltiplo, processamento RAG automático, indicador de status |
| SA-05 | Como school_admin, quero liberar acesso de alunos específicos aos agentes dos cursos adquiridos | Interface de busca de aluno por email + toggle de liberação por agente |
| SA-06 | Como school_admin, quero visualizar métricas de uso dos agentes | Dashboard com chats iniciados, mensagens trocadas, tokens consumidos |
| SA-07 | Como school_admin, quero definir o link de compra do curso para alunos sem acesso | Campo URL no cadastro do curso, exibido no card bloqueado do aluno |

### 3.2 Persona: Student (Aluno)

**Perfil**: Aluno de curso online. Idade 18-45. Busca suporte rápido e personalizado.

**User Stories**:

| ID | User Story | Critério de Aceite |
|----|------------|-------------------|
| ST-01 | Como student, quero criar minha conta com email e senha | Registro com email único, confirmação de senha |
| ST-02 | Como student, quero ver um dashboard com cards dos agentes liberados no topo | Cards com nome do agente, nome do curso, escola, botão "Conversar" |
| ST-03 | Como student, quero ver cards de agentes bloqueados com ícone de cadeado | Cards com cadeado + botão "Desbloquear" → redirect para link de compra |
| ST-04 | Como student, quero iniciar múltiplos chats com cada agente | Botão "Novo chat" por agente, lista de chats anteriores |
| ST-05 | Como student, quero alternar entre GPT-5.4 e GPT-5-mini durante o chat | Toggle/dropdown na tela de chat, troca sem perder contexto |
| ST-06 | Como student, quero que meu histórico de chats seja persistido | Todos os chats e mensagens salvos e acessíveis ao reabrir |
| ST-07 | Como student, quero ver a qual escola pertence cada agente | Nome da escola exibido no card do agente |

### 3.3 Persona: Platform Admin (Administrador da Plataforma)

**Perfil**: Equipe interna do Wine IA. Acesso total ao sistema.

**User Stories**:

| ID | User Story | Critério de Aceite |
|----|------------|-------------------|
| PA-01 | Como platform_admin, quero gerenciar todas as escolas cadastradas | CRUD de escolas, ativar/desativar, visualizar dados |
| PA-02 | Como platform_admin, quero monitorar consumo global de tokens de IA | Dashboard com consumo por escola, por agente, por período |
| PA-03 | Como platform_admin, quero gerenciar planos e assinaturas | CRUD de planos, associar escola a plano, verificar limites |
| PA-04 | Como platform_admin, quero visualizar métricas globais da plataforma | Total escolas, alunos, chats, tokens, receita estimada |
| PA-05 | Como platform_admin, quero poder impersonar um school_admin para suporte | Botão "Acessar como" no painel de gestão de escolas |

---

## 4. Escopo

### 4.1 Dentro do Escopo (MVP)

- Landing page pública com apresentação, planos e CTA
- Cadastro e autenticação de escolas (school_admin) e alunos (student) via email
- Redirecionamento pós-login baseado em role
- Painel administrativo da escola (CRUD cursos, agentes, liberação de alunos)
- Upload de arquivos PDF/MD para treinamento RAG dos agentes
- Dashboard do aluno com cards de agentes (liberados + bloqueados)
- Sistema de chat multi-sessão com histórico persistente
- Alternância de modelos GPT-5.4 ↔ GPT-5-mini em tempo de execução
- Sistema de liberação manual de agentes por aluno
- Painel básico do platform_admin
- Sistema de planos por volume de alunos

### 4.2 Fora do Escopo (MVP)

| Item | Justificativa |
|------|---------------|
| Docker | Restrição explícita do projeto |
| Testes automatizados | Restrição explícita do projeto |
| Bancos além de SQLite | Restrição explícita do projeto |
| App mobile nativo | Foco em web responsiva para MVP |
| Gateway de pagamento integrado | Link externo de compra para MVP |
| Provedores de IA além de OpenAI | Abstração preparada, mas implementação futura |
| Notificações push/email | Futuro — v1.2 |
| API REST pública | Futuro — v1.3 |
| Chat em tempo real (WebSocket) | MVP usa request-response HTTP; WebSocket futuro |
| Internacionalização (i18n) | Interface em pt-BR apenas para MVP |

### 4.3 Features Adicionais Identificadas (Arquiteto)

| Feature | Justificativa |
|---------|---------------|
| **Feedback por mensagem** (👍/👎) | Essencial para medir qualidade das respostas e iterar prompts |
| **Indicador de processamento RAG** | UX crítica — school_admin precisa saber quando o agente terminou de ser treinado |
| **Limite de tokens por plano** | Controle financeiro essencial para SaaS com custo variável de IA |
| **Soft delete** | Proteção contra exclusão acidental de dados críticos (cursos, agentes) |
| **Audit log básico** | Rastreabilidade de ações administrativas para compliance |

---

## 5. Arquitetura Técnica

### 5.1 Diagrama de Arquitetura Geral

```mermaid
graph TD
    subgraph Cliente
        A[Browser do Aluno]
        B[Browser do School Admin]
        C[Browser do Platform Admin]
    end

    subgraph Django Application Server
        D[URL Router]
        E[TenantMiddleware]
        F[Authentication Backend - Email]
        G[Class-Based Views]
        H[Template Engine - Django Templates]
    end

    subgraph Business Logic Layer
        I[Accounts App]
        J[Schools App]
        K[Courses App]
        L[Agents App]
        M[Chats App]
        N[Billing App]
        O[Web App]
        P[Platform App]
    end

    subgraph AI Layer
        Q[LangChain Orchestrator]
        R[LangGraph Conversation Flow]
        S[RAG Pipeline]
        T[LLM Provider Abstraction]
    end

    subgraph Data Layer
        U[(SQLite Database)]
        V[(FAISS Vector Store - File System)]
        W[/Media Files - PDF/MD/]
    end

    subgraph External Services
        X[OpenAI API - GPT-5.4 / GPT-5-mini]
        Y[OpenAI Embeddings - text-embedding-3-small]
    end

    A & B & C --> D
    D --> E --> F --> G
    G --> H
    G --> I & J & K & L & M & N & O & P
    L & M --> Q --> R
    Q --> S --> V
    S --> Y
    R --> T --> X
    I & J & K & L & M & N --> U
    K --> W
```

### 5.2 Estratégia Multi-Tenant (Shared Database / Shared Schema)

**Modelo escolhido**: Shared Database + Shared Schema — todos os tenants compartilham o mesmo banco e as mesmas tabelas. O isolamento é garantido por filtros em nível de aplicação.

**Justificativa**: Para SQLite (single-file database), este é o único modelo viável e o mais simples de implementar. A segurança do isolamento depende de implementação disciplinada em 3 camadas:

#### Camada 1: Middleware (`TenantMiddleware`)

```python
# core/middleware.py
class TenantMiddleware:
    '''
    Injeta request.current_school baseado no usuário autenticado.
    - school_admin: school vinculada diretamente ao user
    - student: school derivada do contexto da requisição (URL ou sessão)
    - platform_admin: acesso cross-tenant (request.current_school = None)
    '''
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.current_school = None
        if hasattr(request, 'user') and request.user.is_authenticated:
            if request.user.role == 'school_admin':
                request.current_school = request.user.school_profile.school
            elif request.user.role == 'student':
                # Derivado da sessão ou URL
                school_id = request.session.get('active_school_id')
                if school_id:
                    request.current_school = School.objects.get(id=school_id)
        return self.get_response(request)
```

#### Camada 2: QuerySet Mixin (`TenantQuerySetMixin`)

```python
# core/mixins.py
class TenantQuerySetMixin:
    '''
    Mixin para views que filtra automaticamente querysets por school.
    Deve ser herdado por todas as views que acessam dados tenant-específicos.
    '''
    def get_queryset(self):
        qs = super().get_queryset()
        if self.request.current_school:
            return qs.filter(school=self.request.current_school)
        return qs
```

#### Camada 3: Permissões Customizadas

```python
# core/permissions.py
class IsSchoolAdmin(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'school_admin'

class IsStudent(BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and request.user.role == 'student'

class BelongsToSchool(BasePermission):
    def has_object_permission(self, request, view, obj):
        if hasattr(obj, 'school'):
            return obj.school == request.current_school
        return False
```

### 5.3 Fluxo de Autenticação

```mermaid
sequenceDiagram
    participant U as Usuário
    participant L as LoginView
    participant A as AuthBackend
    participant M as Middleware
    participant R as Router

    U->>L: POST /accounts/login/ (email + senha)
    L->>A: authenticate(email, password)
    A->>A: Busca User por email (USERNAME_FIELD)
    A->>A: Verifica senha (PBKDF2)
    alt Credenciais válidas
        A-->>L: User object
        L->>M: request.user definido
        M->>M: TenantMiddleware define request.current_school
        M->>R: Redireciona por role
        alt role == school_admin
            R-->>U: 302 → /school/dashboard/
        else role == student
            R-->>U: 302 → /student/dashboard/
        else role == platform_admin
            R-->>U: 302 → /platform/dashboard/
        end
    else Credenciais inválidas
        A-->>L: None
        L-->>U: Erro: email ou senha inválidos
    end
```

**Custom Authentication Backend**:

```python
# accounts/backends.py
from django.contrib.auth.backends import ModelBackend
from django.contrib.auth import get_user_model

User = get_user_model()

class EmailAuthBackend(ModelBackend):
    def authenticate(self, request, email=None, password=None, **kwargs):
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return None
        if user.check_password(password) and self.user_can_authenticate(user):
            return user
        return None
```

### 5.4 Fluxo dos Agentes de IA

```mermaid
graph TD
    subgraph Treinamento - School Admin
        A[Upload PDF/MD] --> B[Extração de Texto]
        B --> C[Chunking - RecursiveCharacterTextSplitter]
        C --> D[Embedding - text-embedding-3-small]
        D --> E[Armazenamento FAISS - 1 index por agente]
        E --> F[Status: trained = True]
    end

    subgraph Chat - Student
        G[Mensagem do Aluno] --> H[Carregar Histórico da Sessão]
        H --> I[Busca Semântica no FAISS - Top 5 chunks]
        I --> J[Montar Prompt Completo]
        J --> K{Modelo Selecionado}
        K -->|GPT-5.4| L[OpenAI GPT-5.4]
        K -->|GPT-5-mini| M[OpenAI GPT-5-mini]
        L & M --> N[Resposta do LLM]
        N --> O[Salvar Mensagem no DB]
        O --> P[Retornar Resposta ao Aluno]
    end

    subgraph Composição do Prompt
        J --> Q[System Prompt do Agente]
        J --> R[Contexto RAG - chunks relevantes]
        J --> S[Histórico Recente - últimas N mensagens]
        J --> T[Mensagem Atual do Aluno]
    end
```

**Estrutura do prompt montado**:

```python
# Ordem de composição do prompt
prompt_template = '''
[SYSTEM]
{agent.system_prompt}

Estilo de comunicação: {agent.communication_style}
Curso: {course.name}
Ementa: {course.syllabus}

[CONTEXTO DO CURSO - RAG]
{retrieved_chunks}

[HISTÓRICO DA CONVERSA]
{chat_history}

[MENSAGEM DO ALUNO]
{user_message}
'''
```

---

## 6. Estrutura de Apps Django

| App | Responsabilidade | Models Principais |
|-----|-----------------|-------------------|
| `core` | Abstract base model, middleware multi-tenant, mixins, permissões customizadas, template tags globais, management commands | `AbstractBaseModel` |
| `accounts` | Custom User model (email login), authentication backend, registro, login/logout, perfis, redirecionamento por role | `User` |
| `schools` | Gestão de escolas, perfil do school_admin, dashboard administrativo | `School`, `SchoolAdminProfile` |
| `courses` | CRUD de cursos, upload de materiais PDF/MD, gestão de arquivos | `Course`, `CourseMaterial` |
| `agents` | Criação e configuração de agentes, pipeline RAG, treinamento, provider LLM, abstração de modelos | `Agent`, `AgentDocument`, `DocumentChunk` |
| `chats` | Sessões de chat, mensagens, histórico persistente, alternância de modelo, feedback | `ChatSession`, `Message`, `MessageFeedback` |
| `enrollments` | Relação aluno-curso-escola, liberação de acesso, controle de permissões por agente | `Enrollment` |
| `billing` | Planos de assinatura, limites por plano, controle de uso de tokens | `Plan`, `Subscription`, `TokenUsageLog` |
| `web` | Landing page pública, páginas institucionais, templates públicos | — (views e templates apenas) |
| `platform` | Painel do platform_admin, gestão global, métricas cross-tenant | — (views e templates apenas) |

**Justificativa da separação `enrollments`**: Extraído de `schools` para isolar a lógica complexa de liberação de acesso aluno↔agente, que envolve relações M2M entre alunos, cursos e escolas. Evita acoplamento excessivo entre `schools` e `accounts`.

---

## 7. Modelagem de Dados

### 7.1 Abstract Base Model (`core/models.py`)

```python
import uuid
from django.db import models

class AbstractBaseModel(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract = True
```

**Justificativa UUID**: Evita exposição de IDs sequenciais em URLs, melhora segurança multi-tenant.

### 7.2 User (`accounts/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK, default=uuid4 | Identificador único |
| `email` | EmailField | unique, `USERNAME_FIELD` | Email para login |
| `first_name` | CharField(150) | — | Nome |
| `last_name` | CharField(150) | — | Sobrenome |
| `role` | CharField(20) | choices: `school_admin`, `student`, `platform_admin` | Papel do usuário |
| `is_active` | BooleanField | default=True | Conta ativa |
| `is_staff` | BooleanField | default=False | Acesso ao Django admin |
| `date_joined` | DateTimeField | auto_now_add | Data de criação |
| `created_at` | DateTimeField | auto_now_add | Herdado |
| `updated_at` | DateTimeField | auto_now | Herdado |

**Nota**: `USERNAME_FIELD = 'email'`, `REQUIRED_FIELDS = ['first_name', 'last_name']`. Sem campo `username`.

### 7.3 School (`schools/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `name` | CharField(255) | — | Nome da escola |
| `slug` | SlugField(255) | unique | URL-friendly identifier |
| `description` | TextField | blank=True | Descrição da escola |
| `email` | EmailField | — | Email de contato |
| `cnpj` | CharField(18) | blank=True, null=True | CNPJ opcional |
| `logo` | ImageField | blank=True, null=True | Logo da escola |
| `is_active` | BooleanField | default=True | Escola ativa |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

### 7.4 SchoolAdminProfile (`schools/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `user` | OneToOneField(User) | on_delete=CASCADE, related_name='school_profile' | Usuário admin |
| `school` | ForeignKey(School) | on_delete=CASCADE, related_name='admins' | Escola vinculada |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

**Índice**: `(user, school)` unique_together.

### 7.5 Course (`courses/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `school` | ForeignKey(School) | on_delete=CASCADE, related_name='courses' | Escola dona |
| `name` | CharField(255) | — | Nome do curso |
| `slug` | SlugField(255) | — | URL-friendly |
| `description` | TextField | blank=True | Descrição |
| `syllabus` | TextField | — | Ementa completa |
| `purchase_url` | URLField | blank=True | Link de compra externo |
| `is_active` | BooleanField | default=True | Curso ativo |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

**Índice**: `(school, slug)` unique_together. Índice em `school_id`.

### 7.6 CourseMaterial (`courses/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `course` | ForeignKey(Course) | on_delete=CASCADE, related_name='materials' | Curso relacionado |
| `file` | FileField | upload_to='course_materials/' | Arquivo PDF ou MD |
| `original_filename` | CharField(255) | — | Nome original do arquivo |
| `file_type` | CharField(10) | choices: `pdf`, `md` | Tipo do arquivo |
| `file_size` | PositiveIntegerField | — | Tamanho em bytes |
| `is_processed` | BooleanField | default=False | Se já foi processado pelo RAG |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

### 7.7 Agent (`agents/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `course` | OneToOneField(Course) | on_delete=CASCADE, related_name='agent' | Um agente por curso |
| `name` | CharField(255) | — | Nome do agente (ex: "Prof. Ana IA") |
| `system_prompt` | TextField | — | Prompt de sistema (personalidade) |
| `communication_style` | TextField | blank=True | Estilo de comunicação |
| `welcome_message` | TextField | blank=True | Mensagem de boas-vindas no chat |
| `is_trained` | BooleanField | default=False | Se RAG foi processado |
| `is_active` | BooleanField | default=True | Agente ativo |
| `faiss_index_path` | CharField(500) | blank=True | Caminho do index FAISS no filesystem |
| `total_tokens_used` | PositiveIntegerField | default=0 | Acumulador de tokens |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

**Índice**: `course_id` (único via OneToOne).

### 7.8 DocumentChunk (`agents/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `agent` | ForeignKey(Agent) | on_delete=CASCADE, related_name='chunks' | Agente dono |
| `source_material` | ForeignKey(CourseMaterial) | on_delete=CASCADE, null=True | Material de origem |
| `content` | TextField | — | Texto do chunk |
| `chunk_index` | PositiveIntegerField | — | Posição sequencial |
| `metadata` | JSONField | default=dict | Metadados (página, seção) |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

### 7.9 Enrollment (`enrollments/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `student` | ForeignKey(User) | on_delete=CASCADE, related_name='enrollments' | Aluno |
| `course` | ForeignKey(Course) | on_delete=CASCADE, related_name='enrollments' | Curso liberado |
| `school` | ForeignKey(School) | on_delete=CASCADE, related_name='enrollments' | Escola (desnormalizado para queries rápidas) |
| `is_active` | BooleanField | default=True | Matrícula ativa |
| `enrolled_by` | ForeignKey(User) | on_delete=SET_NULL, null=True | Quem liberou o acesso |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

**Índice**: `(student, course)` unique_together. Índices em `student_id`, `course_id`, `school_id`.

### 7.10 ChatSession (`chats/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `agent` | ForeignKey(Agent) | on_delete=CASCADE, related_name='sessions' | Agente do chat |
| `student` | ForeignKey(User) | on_delete=CASCADE, related_name='chat_sessions' | Aluno |
| `title` | CharField(255) | default='Nova conversa' | Título do chat |
| `current_model` | CharField(20) | default='gpt-5-mini', choices | Modelo ativo |
| `is_active` | BooleanField | default=True | Sessão ativa |
| `message_count` | PositiveIntegerField | default=0 | Counter cache |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

**Índice**: `(agent, student)`. Índices em `student_id`, `agent_id`.

### 7.11 Message (`chats/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `session` | ForeignKey(ChatSession) | on_delete=CASCADE, related_name='messages' | Sessão do chat |
| `role` | CharField(20) | choices: `user`, `assistant`, `system` | Papel da mensagem |
| `content` | TextField | — | Conteúdo da mensagem |
| `model_used` | CharField(50) | blank=True | Modelo que gerou (para assistant) |
| `tokens_input` | PositiveIntegerField | default=0 | Tokens de input consumidos |
| `tokens_output` | PositiveIntegerField | default=0 | Tokens de output consumidos |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

**Índice**: `session_id`, `created_at` (para ordenação).

### 7.12 MessageFeedback (`chats/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `message` | OneToOneField(Message) | on_delete=CASCADE | Mensagem avaliada |
| `rating` | CharField(10) | choices: `positive`, `negative` | 👍 ou 👎 |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

### 7.13 Plan (`billing/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `name` | CharField(100) | unique | Nome do plano |
| `slug` | SlugField(100) | unique | Identificador URL |
| `max_students` | PositiveIntegerField | — | Limite de alunos |
| `max_agents` | PositiveIntegerField | — | Limite de agentes |
| `max_storage_mb` | PositiveIntegerField | — | Limite de armazenamento |
| `max_tokens_month` | PositiveIntegerField | — | Limite de tokens/mês |
| `price_monthly` | DecimalField(10,2) | — | Preço mensal em BRL |
| `is_active` | BooleanField | default=True | Plano ativo |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

### 7.14 Subscription (`billing/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `school` | OneToOneField(School) | on_delete=CASCADE, related_name='subscription' | Escola assinante |
| `plan` | ForeignKey(Plan) | on_delete=PROTECT | Plano atual |
| `status` | CharField(20) | choices: `active`, `cancelled`, `suspended` | Status da assinatura |
| `tokens_used_this_month` | PositiveIntegerField | default=0 | Tokens consumidos no mês |
| `current_period_start` | DateField | — | Início do período |
| `current_period_end` | DateField | — | Fim do período |
| `created_at` / `updated_at` | DateTimeField | Herdados | — |

### 7.15 TokenUsageLog (`billing/models.py`)

| Campo | Tipo | Constraints | Descrição |
|-------|------|-------------|-----------|
| `id` | UUIDField | PK | — |
| `school` | ForeignKey(School) | on_delete=CASCADE | Escola |
| `agent` | ForeignKey(Agent) | on_delete=SET_NULL, null=True | Agente |
| `tokens_input` | PositiveIntegerField | — | Tokens de input |
| `tokens_output` | PositiveIntegerField | — | Tokens de output |
| `model_used` | CharField(50) | — | Modelo utilizado |
| `created_at` | DateTimeField | auto_now_add | Timestamp |

### 7.16 Diagrama ER

```mermaid
erDiagram
    User ||--o| SchoolAdminProfile : "has profile"
    SchoolAdminProfile }o--|| School : "manages"
    School ||--o{ Course : "has"
    School ||--o{ Enrollment : "has"
    Course ||--|| Agent : "has one"
    Course ||--o{ CourseMaterial : "has"
    Agent ||--o{ DocumentChunk : "has"
    Agent ||--o{ ChatSession : "has"
    CourseMaterial ||--o{ DocumentChunk : "source"
    User ||--o{ Enrollment : "enrolled in"
    Enrollment }o--|| Course : "for"
    User ||--o{ ChatSession : "participates"
    ChatSession ||--o{ Message : "contains"
    Message ||--o| MessageFeedback : "has"
    School ||--|| Subscription : "has"
    Subscription }o--|| Plan : "uses"
    School ||--o{ TokenUsageLog : "logs"
    Agent ||--o{ TokenUsageLog : "logs"

    User {
        uuid id PK
        string email UK
        string first_name
        string last_name
        string role
        boolean is_active
    }
    School {
        uuid id PK
        string name
        string slug UK
        string email
        boolean is_active
    }
    Course {
        uuid id PK
        uuid school_id FK
        string name
        text syllabus
        url purchase_url
    }
    Agent {
        uuid id PK
        uuid course_id FK
        string name
        text system_prompt
        boolean is_trained
        string faiss_index_path
    }
    ChatSession {
        uuid id PK
        uuid agent_id FK
        uuid student_id FK
        string current_model
        string title
    }
    Message {
        uuid id PK
        uuid session_id FK
        string role
        text content
        string model_used
        int tokens_input
        int tokens_output
    }
    Enrollment {
        uuid id PK
        uuid student_id FK
        uuid course_id FK
        uuid school_id FK
        boolean is_active
    }
    Plan {
        uuid id PK
        string name UK
        int max_students
        int max_agents
        decimal price_monthly
    }
    Subscription {
        uuid id PK
        uuid school_id FK
        uuid plan_id FK
        string status
        int tokens_used_this_month
    }
```

---

## 8. Especificação de Endpoints/Views

### 8.1 Autenticação (`accounts/urls.py`)

| Endpoint | Método | CBV | Permissão | Descrição |
|----------|--------|-----|-----------|-----------|
| `/accounts/register/school/` | GET, POST | `SchoolRegisterView(CreateView)` | Público | Registro de escola + school_admin |
| `/accounts/register/student/` | GET, POST | `StudentRegisterView(CreateView)` | Público | Registro de aluno |
| `/accounts/login/` | GET, POST | `CustomLoginView(LoginView)` | Público | Login via email com redirect por role |
| `/accounts/logout/` | POST | `LogoutView` | Autenticado | Logout |
| `/accounts/profile/` | GET, POST | `ProfileUpdateView(UpdateView)` | Autenticado | Editar perfil |

### 8.2 School Admin (`schools/urls.py`)

| Endpoint | Método | CBV | Permissão | Descrição |
|----------|--------|-----|-----------|-----------|
| `/school/dashboard/` | GET | `SchoolDashboardView(TemplateView)` | IsSchoolAdmin | Dashboard com métricas |
| `/school/courses/` | GET | `CourseListView(ListView)` | IsSchoolAdmin + TenantMixin | Lista de cursos |
| `/school/courses/create/` | GET, POST | `CourseCreateView(CreateView)` | IsSchoolAdmin + TenantMixin | Criar curso |
| `/school/courses/<uuid:pk>/edit/` | GET, POST | `CourseUpdateView(UpdateView)` | IsSchoolAdmin + BelongsToSchool | Editar curso |
| `/school/courses/<uuid:pk>/delete/` | POST | `CourseDeleteView(DeleteView)` | IsSchoolAdmin + BelongsToSchool | Deletar curso (soft) |
| `/school/courses/<uuid:pk>/upload/` | GET, POST | `MaterialUploadView(CreateView)` | IsSchoolAdmin + BelongsToSchool | Upload PDF/MD |
| `/school/agents/` | GET | `AgentListView(ListView)` | IsSchoolAdmin + TenantMixin | Lista de agentes |
| `/school/agents/create/<uuid:course_pk>/` | GET, POST | `AgentCreateView(CreateView)` | IsSchoolAdmin | Criar agente para curso |
| `/school/agents/<uuid:pk>/edit/` | GET, POST | `AgentUpdateView(UpdateView)` | IsSchoolAdmin + BelongsToSchool | Editar configuração |
| `/school/agents/<uuid:pk>/train/` | POST | `AgentTrainView(View)` | IsSchoolAdmin + BelongsToSchool | Disparar treinamento RAG |
| `/school/students/` | GET | `StudentListView(ListView)` | IsSchoolAdmin + TenantMixin | Lista de alunos vinculados |
| `/school/students/enroll/` | POST | `EnrollStudentView(CreateView)` | IsSchoolAdmin | Liberar acesso de aluno |
| `/school/students/<uuid:pk>/unenroll/` | POST | `UnenrollStudentView(UpdateView)` | IsSchoolAdmin | Revogar acesso |

### 8.3 Student (`chats/urls.py` + `enrollments/urls.py`)

| Endpoint | Método | CBV | Permissão | Descrição |
|----------|--------|-----|-----------|-----------|
| `/student/dashboard/` | GET | `StudentDashboardView(TemplateView)` | IsStudent | Dashboard com cards de agentes |
| `/student/chat/<uuid:agent_pk>/new/` | POST | `ChatSessionCreateView(CreateView)` | IsStudent + HasEnrollment | Iniciar novo chat |
| `/student/chat/<uuid:session_pk>/` | GET | `ChatView(DetailView)` | IsStudent + OwnsSession | Tela de chat |
| `/student/chat/<uuid:session_pk>/send/` | POST | `SendMessageView(View)` | IsStudent + OwnsSession | Enviar mensagem |
| `/student/chat/<uuid:session_pk>/model/` | POST | `SwitchModelView(View)` | IsStudent + OwnsSession | Alternar modelo GPT |
| `/student/chat/<uuid:session_pk>/history/` | GET | `ChatHistoryView(ListView)` | IsStudent + OwnsSession | Histórico de mensagens |
| `/student/chats/` | GET | `ChatSessionListView(ListView)` | IsStudent | Lista de todos os chats |
| `/student/feedback/<uuid:message_pk>/` | POST | `MessageFeedbackView(CreateView)` | IsStudent | Feedback 👍/👎 |

### 8.4 Platform Admin (`platform/urls.py`)

| Endpoint | Método | CBV | Permissão | Descrição |
|----------|--------|-----|-----------|-----------|
| `/platform/dashboard/` | GET | `PlatformDashboardView(TemplateView)` | IsPlatformAdmin | Métricas globais |
| `/platform/schools/` | GET | `SchoolManagementListView(ListView)` | IsPlatformAdmin | Lista de escolas |
| `/platform/schools/<uuid:pk>/` | GET | `SchoolDetailView(DetailView)` | IsPlatformAdmin | Detalhes da escola |
| `/platform/schools/<uuid:pk>/toggle/` | POST | `SchoolToggleView(View)` | IsPlatformAdmin | Ativar/desativar escola |
| `/platform/plans/` | GET | `PlanListView(ListView)` | IsPlatformAdmin | Lista de planos |
| `/platform/plans/create/` | GET, POST | `PlanCreateView(CreateView)` | IsPlatformAdmin | Criar plano |
| `/platform/plans/<uuid:pk>/edit/` | GET, POST | `PlanUpdateView(UpdateView)` | IsPlatformAdmin | Editar plano |
| `/platform/usage/` | GET | `TokenUsageView(TemplateView)` | IsPlatformAdmin | Relatório de uso de tokens |

### 8.5 Público (`web/urls.py`)

| Endpoint | Método | CBV | Permissão | Descrição |
|----------|--------|-----|-----------|-----------|
| `/` | GET | `LandingPageView(TemplateView)` | Público | Landing page com planos e CTA |
| `/pricing/` | GET | `PricingView(ListView)` | Público | Página de planos detalhada |
| `/privacy/` | GET | `PrivacyPolicyView(TemplateView)` | Público | Política de privacidade (LGPD) |
| `/terms/` | GET | `TermsView(TemplateView)` | Público | Termos de uso |

---

## 9. Integração com IA

### 9.1 Frameworks Escolhidos e Justificativas

| Framework | Uso | Justificativa |
|-----------|-----|---------------|
| **LangChain** | Orquestração RAG, chunking, embeddings, document loaders | Padrão de mercado, loaders nativos para PDF/MD, integração madura com FAISS e OpenAI |
| **LangGraph** | Gestão de fluxo conversacional, controle de estado | Permite criar grafos de conversa com memória, checkpoints e controle fino do fluxo agente→resposta |
| **FAISS** | Vector store para embeddings | File-based (sem banco adicional), alta performance em busca vetorial, compatível com restrição SQLite-only |
| **OpenAI SDK** | Acesso aos modelos GPT-5.4 e GPT-5-mini | Provider primário, modelos mais avançados disponíveis |

### 9.2 Estratégia de RAG Detalhada

#### Pipeline de Ingestão

```python
# agents/rag.py
from langchain_community.document_loaders import PyPDFLoader, UnstructuredMarkdownLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

class RAGPipeline:
    CHUNK_SIZE = 1000
    CHUNK_OVERLAP = 200
    EMBEDDING_MODEL = 'text-embedding-3-small'
    TOP_K = 5

    def __init__(self, agent):
        self.agent = agent
        self.embeddings = OpenAIEmbeddings(model=self.EMBEDDING_MODEL)
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=self.CHUNK_SIZE,
            chunk_overlap=self.CHUNK_OVERLAP,
            separators=['\n\n', '\n', '. ', ' ', '']
        )

    def load_document(self, file_path, file_type):
        if file_type == 'pdf':
            return PyPDFLoader(file_path).load()
        elif file_type == 'md':
            return UnstructuredMarkdownLoader(file_path).load()

    def process_materials(self):
        all_chunks = []
        for material in self.agent.course.materials.filter(is_processed=False):
            docs = self.load_document(material.file.path, material.file_type)
            chunks = self.splitter.split_documents(docs)
            all_chunks.extend(chunks)
            material.is_processed = True
            material.save()

        if all_chunks:
            vectorstore = FAISS.from_documents(all_chunks, self.embeddings)
            index_path = f'vector_stores/agent_{self.agent.id}'
            vectorstore.save_local(index_path)
            self.agent.faiss_index_path = index_path
            self.agent.is_trained = True
            self.agent.save()

    def retrieve(self, query):
        if not self.agent.faiss_index_path:
            return []
        vectorstore = FAISS.load_local(
            self.agent.faiss_index_path,
            self.embeddings,
            allow_dangerous_deserialization=True
        )
        return vectorstore.similarity_search(query, k=self.TOP_K)
```

**Justificativa dos parâmetros de chunking**:
- `chunk_size=1000`: Balanceamento entre contexto suficiente e precisão de busca
- `chunk_overlap=200`: Evita perda de contexto em fronteiras de chunks
- `TOP_K=5`: 5 chunks retornados para contexto adequado sem exceder limites de token

#### Um Index FAISS por Agente

Cada agente possui seu próprio index FAISS no filesystem (`vector_stores/agent_{uuid}/`). **Justificativa**: Isolamento total de dados entre agentes; rebuild do index não afeta outros agentes; facilita exclusão de dados.

### 9.3 Gestão de Contexto e Histórico

```python
# agents/conversation.py
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage
from langchain_openai import ChatOpenAI

class ConversationManager:
    MAX_HISTORY_MESSAGES = 20  # Últimas 20 mensagens

    def __init__(self, agent, session):
        self.agent = agent
        self.session = session
        self.rag = RAGPipeline(agent)

    def build_messages(self, user_message):
        # 1. System prompt
        system_content = f'''{self.agent.system_prompt}

Estilo de comunicação: {self.agent.communication_style}
Curso: {self.agent.course.name}
Ementa: {self.agent.course.syllabus}'''

        # 2. RAG context
        retrieved = self.rag.retrieve(user_message)
        if retrieved:
            context = '\n\n'.join([doc.page_content for doc in retrieved])
            system_content += f'\n\n[CONTEXTO DO CURSO]\n{context}'

        messages = [SystemMessage(content=system_content)]

        # 3. Chat history
        history = self.session.messages.order_by('created_at')[:self.MAX_HISTORY_MESSAGES]
        for msg in history:
            if msg.role == 'user':
                messages.append(HumanMessage(content=msg.content))
            elif msg.role == 'assistant':
                messages.append(AIMessage(content=msg.content))

        # 4. Current message
        messages.append(HumanMessage(content=user_message))
        return messages

    def get_response(self, user_message):
        messages = self.build_messages(user_message)
        llm = LLMProvider.get_llm(self.session.current_model)
        response = llm.invoke(messages)
        return response
```

### 9.4 Estratégia de Cache de Tokens

| Aspecto | Decisão | Justificativa |
|---------|---------|---------------|
| **Backend** | `django.core.cache.backends.locmem.LocMemCache` | Sem dependência externa, nativo Django |
| **Chave** | Hash SHA-256 de: `agent_id + model + últimas 3 mensagens + query` | Captura contexto suficiente para cache hit relevante |
| **TTL** | 30 minutos | Respostas educacionais têm estabilidade temporal |
| **Invalidação** | Ao retreinar o agente (rebuild FAISS) | Novo conteúdo RAG invalida respostas cacheadas |
| **Escopo** | Apenas respostas do LLM, não embeddings | Embeddings já são cacheados pelo FAISS local |

```python
# agents/cache.py
import hashlib
from django.core.cache import cache

class LLMCache:
    TTL = 1800  # 30 minutos

    @staticmethod
    def get_cache_key(agent_id, model, history_tail, query):
        raw = f'{agent_id}:{model}:{history_tail}:{query}'
        return f'llm_response:{hashlib.sha256(raw.encode()).hexdigest()}'

    @staticmethod
    def get(key):
        return cache.get(key)

    @staticmethod
    def set(key, response):
        cache.set(key, response, LLMCache.TTL)

    @staticmethod
    def invalidate_agent(agent_id):
        # Chamado ao retreinar o agente
        # LocMemCache não suporta pattern delete,
        # então usamos prefix tracking
        cache.delete_pattern(f'llm_response:*{agent_id}*')
```

### 9.5 Abstração para Múltiplos Provedores

```python
# agents/llm_provider.py
from abc import ABC, abstractmethod
from langchain_openai import ChatOpenAI

class BaseLLMProvider(ABC):
    @abstractmethod
    def get_llm(self, model_name: str, **kwargs):
        pass

    @abstractmethod
    def list_models(self) -> list:
        pass

class OpenAIProvider(BaseLLMProvider):
    MODELS = {
        'gpt-5.4': {'name': 'gpt-5.4', 'label': 'GPT-5.4 (Avançado)', 'max_tokens': 8192},
        'gpt-5-mini': {'name': 'gpt-5-mini', 'label': 'GPT-5 Mini (Rápido)', 'max_tokens': 4096},
    }

    def get_llm(self, model_name: str, **kwargs):
        model_config = self.MODELS.get(model_name)
        if not model_config:
            raise ValueError(f'Modelo não suportado: {model_name}')
        return ChatOpenAI(
            model=model_config['name'],
            max_tokens=model_config['max_tokens'],
            temperature=0.7,
            **kwargs
        )

    def list_models(self) -> list:
        return [
            {'id': k, 'label': v['label']}
            for k, v in self.MODELS.items()
        ]

# Factory
class LLMProvider:
    _providers = {
        'openai': OpenAIProvider(),
    }
    _default = 'openai'

    @classmethod
    def get_llm(cls, model_name: str, provider: str = None):
        provider = provider or cls._default
        return cls._providers[provider].get_llm(model_name)

    @classmethod
    def register_provider(cls, name: str, provider: BaseLLMProvider):
        '''Extensão: registrar novo provider (ex: Anthropic, Gemini)'''
        cls._providers[name] = provider
```

**Extensibilidade**: Para adicionar um novo provider (ex: Anthropic Claude), basta criar uma classe que herda `BaseLLMProvider` e registrar via `LLMProvider.register_provider('anthropic', AnthropicProvider())`.

---

## 10. Design System

### 10.1 Referência Obrigatória

Arquivo de referência: `design-system/index.html`

### 10.2 Tokens Extraídos

#### Cores

| Token | Valor | Uso |
|-------|-------|-----|
| `--brand-black` | `#18181B` (Zinc 900) | Backgrounds escuros, texto principal |
| `--brand-primary` | `#FACC15` (Yellow 400) | CTAs, destaques, badges, ícones ativos |
| `--brand-primary-dark` | `#EAB308` (Yellow 500) | Hover de primary, acentos |
| `--brand-gray` | `#F4F4F5` (Zinc 100) | Backgrounds de cards claros |
| `--bg-base` | `#FAFAFA` (Zinc 50) | Background geral da página |
| `--text-primary` | `#18181B` | Texto principal |
| `--text-secondary` | `#71717A` (Zinc 500) | Texto secundário |
| `--text-muted` | `#A1A1AA` (Zinc 400) | Texto desabilitado/muted |
| `--border-light` | `#E4E4E7` (Zinc 200) | Bordas de cards e inputs |
| `--border-dark` | `#27272A` (Zinc 800) | Bordas em contextos escuros |

#### Tipografia

| Elemento | Família | Peso | Uso |
|----------|---------|------|-----|
| Corpo de texto | `Inter` | 300 (light), 400 (regular), 500 (medium), 600 (semibold) | Todo texto sans-serif |
| Headings (h1-h4) | `Playfair Display` | 400, 600 | Títulos e headings |

#### Shadows

| Token | Valor | Uso |
|-------|-------|-----|
| `--shadow-card` | `0 0 0 1px rgba(0,0,0,0.05), 0 2px 8px rgba(0,0,0,0.05)` | Cards padrão |
| `--shadow-float` | `0 20px 40px -10px rgba(0, 0, 0, 0.1)` | Elementos flutuantes |
| `--shadow-glow` | `0 0 20px rgba(250, 204, 21, 0.3)` | Glow amarelo de destaque |
| `--shadow-brutalist` | `3px 3px 0px 0px rgba(0,0,0,1)` | Botões estilo neo-brutalist |

#### Animações

| Nome | Descrição | Uso |
|------|-----------|-----|
| `fadeInUp` | Opacity 0→1, translateY 20px→0, 0.8s | Entrada de elementos na viewport |
| `float` | translateY 0→-10px→0, 6s infinite | Cards flutuantes |
| `pulse-slow` | Opacity 1→0.8→1 | Indicadores de status |

### 10.3 Regras de Uso

1. **PROIBIDO** usar cores fora da paleta definida
2. **PROIBIDO** usar fontes que não sejam Inter ou Playfair Display
3. Botões primários: `bg-brand-primary` com `border border-black` e `shadow-brutalist`
4. Cards: `bg-white`, `border border-zinc-200`, `shadow-card`, `rounded-2xl`
5. Inputs: `border border-zinc-200`, `rounded-lg`, `focus:border-brand-primary`
6. Estado hover de botões: transição com `translate(2px, 2px)` e remoção da shadow
7. Status badges: fundo com `bg-brand-primary`, texto `text-black`, `font-bold`

---

## 11. Requisitos Não-Funcionais

### 11.1 Segurança

| Requisito | Implementação |
|-----------|---------------|
| CSRF | Proteção habilitada em todos os forms via `{% csrf_token %}` |
| XSS | Templates Django com auto-escaping ativado |
| Upload seguro | Validação de tipo (apenas PDF/MD), limite de 10MB, sanitização de nome |
| Senhas | Hash com Django PBKDF2 (default), validadores de força |
| SQL Injection | ORM Django com parametrização automática |
| Isolamento tenant | 3 camadas: middleware + queryset mixin + permissões |
| Sessões | `SESSION_COOKIE_HTTPONLY=True`, `SESSION_COOKIE_SECURE=True` (prod) |
| CORS | Desabilitado (server-side rendering) |

### 11.2 LGPD

| Requisito | Implementação |
|-----------|---------------|
| Consentimento | Checkbox obrigatório no cadastro com link para política de privacidade |
| Direito de acesso | Endpoint `/accounts/my-data/` exporta dados do usuário em JSON |
| Direito de exclusão | Endpoint `/accounts/delete-account/` com soft delete + anonimização em 30 dias |
| Retenção de dados | Política de 12 meses para logs de chat; dados de conta mantidos enquanto ativa |

### 11.3 Performance

| Aspecto | Estratégia |
|---------|-----------|
| Queries N+1 | Uso obrigatório de `select_related` e `prefetch_related` |
| Índices | Todos os campos FK + campos de busca frequente indexados |
| Cache | LocMemCache para respostas LLM e dashboard queries |
| FAISS | Index local no filesystem, carregado sob demanda |
| Paginação | `Paginator` do Django em todas as listagens (20 itens/página) |
| Static files | `ManifestStaticFilesStorage` com hashing para cache de longo prazo |

### 11.4 Limitações do SQLite

| Limitação | Mitigação |
|-----------|-----------|
| Write lock global | Acceptable para MVP com <10k usuários simultâneos |
| Sem conexões concorrentes | `CONN_MAX_AGE=0` para evitar conexões stale |
| Sem JSONB nativo | Django `JSONField` funciona com SQLite via fallback JSON1 |
| Sem full-text search avançado | Busca delegada ao FAISS para conteúdo RAG |

---

## 12. Planos e Monetização

| Plano | Alunos | Agentes | Armazenamento | Tokens/Mês | Preço |
|-------|--------|---------|---------------|------------|-------|
| **Starter** | Até 50 | 2 | 2 GB | 500.000 | R$ 79/mês |
| **Professional** | Até 200 | 10 | 10 GB | 2.000.000 | R$ 249/mês |
| **Business** | Até 1.000 | 50 | 50 GB | 10.000.000 | R$ 699/mês |
| **Enterprise** | Ilimitado | Ilimitado | 200 GB | 50.000.000 | R$ 1.999/mês |

**Modelo de cobrança**: Mensal, via link externo de pagamento (não integrado no MVP). School admin seleciona plano no cadastro; platform admin associa manualmente após confirmação de pagamento.

**Controle de limites**: Middleware `PlanLimitMiddleware` verifica antes de criar alunos, agentes ou enviar mensagens se o limite do plano foi atingido.

---

## 13. Roadmap de Desenvolvimento em Fases (Checklist)

### Fase 1: Fundação (Semanas 1-2)

- [ ] **Inicializar projeto Django 6.0** com estrutura de diretórios completa
- [ ] **Criar app `core`**: AbstractBaseModel, TenantMiddleware, TenantQuerySetMixin, permissões customizadas (IsSchoolAdmin, IsStudent, IsPlatformAdmin, BelongsToSchool)
- [ ] **Criar app `accounts`**: Custom User model com email como USERNAME_FIELD, UserManager customizado, EmailAuthBackend
- [ ] **Configurar settings.py**: AUTH_USER_MODEL, AUTHENTICATION_BACKENDS, INSTALLED_APPS, MIDDLEWARE order, MEDIA_ROOT, STATIC_ROOT
- [ ] **Implementar forms de autenticação**: LoginForm (email + senha), SchoolRegisterForm, StudentRegisterForm
- [ ] **Implementar CBVs de autenticação**: CustomLoginView com redirect por role, SchoolRegisterView, StudentRegisterView, LogoutView
- [ ] **Criar app `schools`**: Models School e SchoolAdminProfile, forms, admin
- [ ] **Criar app `courses`**: Models Course e CourseMaterial, forms com validação de upload (PDF/MD, 10MB max)
- [ ] **Criar app `agents`**: Model Agent e DocumentChunk, forms de criação/edição
- [ ] **Criar app `chats`**: Models ChatSession, Message, MessageFeedback
- [ ] **Criar app `enrollments`**: Model Enrollment com unique_together
- [ ] **Criar app `billing`**: Models Plan, Subscription, TokenUsageLog
- [ ] **Rodar makemigrations e migrate** para todos os apps
- [ ] **Criar superuser** platform_admin via management command
- [ ] **Configurar URLs raiz** incluindo todos os apps

### Fase 2: Painéis Administrativos (Semanas 3-4)

- [ ] **Landing page pública** (`web` app): Template baseado no design system com hero, features, planos, CTA, footer
- [ ] **Template base**: base.html com navbar, sidebar (admin), footer, blocos de conteúdo, CSS do design system
- [ ] **Dashboard school_admin**: SchoolDashboardView com métricas (total cursos, agentes, alunos, chats)
- [ ] **CRUD de Cursos**: CourseListView, CourseCreateView, CourseUpdateView, CourseDeleteView com TenantQuerySetMixin
- [ ] **Upload de materiais**: MaterialUploadView com validação de tipo e tamanho, progress indicator
- [ ] **CRUD de Agentes**: AgentListView, AgentCreateView (vinculado a curso), AgentUpdateView
- [ ] **Gestão de alunos**: StudentListView (alunos da escola), EnrollStudentView (busca por email + toggle), UnenrollStudentView
- [ ] **Redirect pós-login funcional** para os 3 roles

### Fase 3: Pipeline RAG e Chat (Semanas 5-6)

- [ ] **Instalar dependências IA**: langchain, langchain-openai, langchain-community, faiss-cpu, pypdf, unstructured
- [ ] **Implementar RAGPipeline** (`agents/rag.py`): load_document, process_materials, retrieve
- [ ] **Implementar AgentTrainView**: Dispara processamento RAG, atualiza is_trained, salva faiss_index_path
- [ ] **Indicador de status de treinamento** na UI do school_admin (badge: treinado/não treinado/processando)
- [ ] **Implementar ConversationManager** (`agents/conversation.py`): build_messages, get_response
- [ ] **Implementar LLMProvider** com abstração BaseLLMProvider e OpenAIProvider
- [ ] **Tela de chat do aluno**: ChatView com histórico, input de mensagem, exibição de respostas
- [ ] **SendMessageView**: Recebe mensagem, chama ConversationManager, salva Message (user + assistant), retorna resposta
- [ ] **SwitchModelView**: Altera current_model da ChatSession sem perder histórico
- [ ] **ChatSessionCreateView**: Cria nova sessão de chat vinculada ao agente
- [ ] **ChatSessionListView**: Lista todos os chats do aluno agrupados por agente
- [ ] **Implementar LLMCache** (`agents/cache.py`): Cache de respostas com invalidação por agente

### Fase 4: Dashboard do Aluno e Liberações (Semanas 7-8)

- [ ] **StudentDashboardView**: Cards de agentes liberados (topo) + cards bloqueados (abaixo)
- [ ] **Card de agente liberado**: Nome, curso, escola, botão "Conversar", número de chats
- [ ] **Card de agente bloqueado**: Ícone de cadeado, nome do curso, botão "Desbloquear" → redirect para purchase_url
- [ ] **Sistema de feedback por mensagem**: MessageFeedbackView (👍/👎)
- [ ] **Histórico de chats persistente**: Reabrir chat mantém todas as mensagens
- [ ] **Welcome message**: Ao criar novo chat, exibir welcome_message do agente como primeira mensagem
- [ ] **Painel platform_admin básico**: PlatformDashboardView, SchoolManagementListView, SchoolToggleView
- [ ] **PlanListView e PlanCreateView** no painel platform_admin
- [ ] **TokenUsageView** com relatório de consumo por escola/período
- [ ] **PlanLimitMiddleware**: Verificação de limites antes de criar alunos/agentes/mensagens
- [ ] **Polimento de UI**: Aplicar design system em todos os templates, responsividade, animações
- [ ] **Testes manuais end-to-end**: Fluxo completo school_admin → aluno → chat

### Fase 5: v1.1 — Refinamentos (Semanas 9-10)

- [ ] Cache de tokens otimizado com métricas de hit/miss
- [ ] Exportação de histórico de chats (CSV/PDF)
- [ ] Métricas avançadas no dashboard school_admin (gráficos de uso ao longo do tempo)
- [ ] Página de perfil do aluno com dados pessoais e LGPD
- [ ] Endpoint de exclusão de conta (LGPD)
- [ ] Audit log para ações administrativas

### Fase 6: v1.2 — Expansão (Semanas 11-12)

- [ ] Notificações por email (boas-vindas, liberação de acesso)
- [ ] Personalização avançada de prompts (templates pré-definidos)
- [ ] Dashboard de satisfação (análise de feedbacks 👍/👎)
- [ ] Preparação para migração PostgreSQL (documentação de passos)
- [ ] Preparação para segundo provider de IA (Anthropic/Gemini)

---

## 14. Estrutura de Diretórios do Projeto

```
wine_ia/
├── manage.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── PRD.md
├── design-system/
│   └── index.html
├── wine_ia/                        # Projeto Django principal
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
├── core/
│   ├── __init__.py
│   ├── models.py                   # AbstractBaseModel
│   ├── middleware.py               # TenantMiddleware, PlanLimitMiddleware
│   ├── mixins.py                   # TenantQuerySetMixin
│   ├── permissions.py              # IsSchoolAdmin, IsStudent, etc.
│   ├── templatetags/
│   │   ├── __init__.py
│   │   └── core_tags.py
│   └── management/
│       └── commands/
│           └── create_platform_admin.py
├── accounts/
│   ├── __init__.py
│   ├── models.py                   # User (custom)
│   ├── managers.py                 # UserManager
│   ├── backends.py                 # EmailAuthBackend
│   ├── forms.py                    # LoginForm, RegisterForms
│   ├── views.py                    # Login, Register, Profile CBVs
│   ├── urls.py
│   ├── signals.py
│   └── admin.py
├── schools/
│   ├── __init__.py
│   ├── models.py                   # School, SchoolAdminProfile
│   ├── forms.py
│   ├── views.py                    # Dashboard, CRUD
│   ├── urls.py
│   ├── signals.py
│   └── admin.py
├── courses/
│   ├── __init__.py
│   ├── models.py                   # Course, CourseMaterial
│   ├── forms.py
│   ├── views.py                    # CRUD + Upload
│   ├── urls.py
│   └── admin.py
├── agents/
│   ├── __init__.py
│   ├── models.py                   # Agent, DocumentChunk
│   ├── forms.py
│   ├── views.py                    # CRUD + Train
│   ├── urls.py
│   ├── rag.py                      # RAGPipeline
│   ├── conversation.py             # ConversationManager
│   ├── llm_provider.py             # LLMProvider, BaseLLMProvider, OpenAIProvider
│   ├── cache.py                    # LLMCache
│   ├── signals.py
│   └── admin.py
├── chats/
│   ├── __init__.py
│   ├── models.py                   # ChatSession, Message, MessageFeedback
│   ├── forms.py
│   ├── views.py                    # Chat, Send, Switch, History, Feedback
│   ├── urls.py
│   └── admin.py
├── enrollments/
│   ├── __init__.py
│   ├── models.py                   # Enrollment
│   ├── forms.py
│   ├── views.py                    # Enroll, Unenroll
│   ├── urls.py
│   └── admin.py
├── billing/
│   ├── __init__.py
│   ├── models.py                   # Plan, Subscription, TokenUsageLog
│   ├── forms.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── web/
│   ├── __init__.py
│   ├── views.py                    # Landing, Pricing, Privacy, Terms
│   └── urls.py
├── platform/
│   ├── __init__.py
│   ├── views.py                    # Platform Dashboard, School Mgmt
│   └── urls.py
├── templates/
│   ├── base.html                   # Template base com design system
│   ├── includes/
│   │   ├── navbar.html
│   │   ├── sidebar_school.html
│   │   ├── sidebar_platform.html
│   │   └── footer.html
│   ├── accounts/
│   │   ├── login.html
│   │   ├── register_school.html
│   │   ├── register_student.html
│   │   └── profile.html
│   ├── schools/
│   │   ├── dashboard.html
│   │   ├── course_list.html
│   │   ├── course_form.html
│   │   ├── agent_list.html
│   │   ├── agent_form.html
│   │   ├── student_list.html
│   │   └── material_upload.html
│   ├── chats/
│   │   ├── dashboard.html          # Student dashboard com cards
│   │   ├── chat.html               # Tela de chat
│   │   └── session_list.html
│   ├── platform/
│   │   ├── dashboard.html
│   │   ├── school_list.html
│   │   ├── school_detail.html
│   │   ├── plan_list.html
│   │   ├── plan_form.html
│   │   └── usage_report.html
│   └── web/
│       ├── landing.html
│       ├── pricing.html
│       ├── privacy.html
│       └── terms.html
├── static/
│   ├── css/
│   │   └── style.css               # Design system tokens + componentes
│   ├── js/
│   │   ├── chat.js                 # Lógica de chat (envio, scroll, model switch)
│   │   └── main.js                 # Interações gerais
│   └── img/
│       └── logo.svg
├── media/
│   └── course_materials/           # PDFs e MDs uploadados
├── vector_stores/                  # Índices FAISS por agente
│   └── agent_{uuid}/
│       ├── index.faiss
│       └── index.pkl
└── db.sqlite3
```

---

## 15. Variáveis de Ambiente (`.env.example`)

```env
# ============================================
# Wine IA - Variáveis de Ambiente
# ============================================

# Django
DJANGO_SECRET_KEY=your-super-secret-key-change-in-production
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1

# Database (SQLite - configurado no settings.py, sem variável necessária)

# OpenAI
OPENAI_API_KEY=sk-your-openai-api-key-here

# Embedding Model
OPENAI_EMBEDDING_MODEL=text-embedding-3-small

# Default LLM Models
DEFAULT_LLM_MODEL=gpt-5-mini
AVAILABLE_MODELS=gpt-5.4,gpt-5-mini

# RAG Configuration
RAG_CHUNK_SIZE=1000
RAG_CHUNK_OVERLAP=200
RAG_TOP_K=5

# Upload Limits
MAX_UPLOAD_SIZE_MB=10
ALLOWED_UPLOAD_TYPES=pdf,md

# Cache
CACHE_TTL_SECONDS=1800

# Security (Production)
SESSION_COOKIE_SECURE=False
CSRF_COOKIE_SECURE=False
SECURE_SSL_REDIRECT=False

# Media
MEDIA_ROOT=media/
MEDIA_URL=/media/

# Vector Store
VECTOR_STORE_PATH=vector_stores/
```

---

## 16. Riscos e Mitigações

| # | Risco | Probabilidade | Impacto | Mitigação |
|---|-------|---------------|---------|-----------|
| 1 | **SQLite não suporta carga de produção** | Alta | Alto | Monitorar WAL mode performance; planejar migração PostgreSQL para v1.3 |
| 2 | **Indisponibilidade da API OpenAI** | Média | Alto | Retry com backoff exponencial (3 tentativas); mensagem amigável ao usuário; fallback para modelo menor |
| 3 | **Vazamento de dados entre tenants** | Baixa | Crítico | 3 camadas de isolamento (middleware + queryset + permissions); revisão manual de todas as queries |
| 4 | **Custo de tokens excede receita** | Média | Alto | Limites por plano; monitoramento de consumo; cache agressivo; modelo mini como default |
| 5 | **FAISS index corrompido** | Baixa | Médio | Backup dos indexes; botão "Retreinar" no painel do school_admin; chunks salvos no DB |
| 6 | **Upload de arquivos maliciosos** | Média | Alto | Validação de MIME type real (não só extensão); scan de conteúdo; limite de 10MB |
| 7 | **Latência alta no chat** | Média | Médio | Cache de respostas; modelo mini como default; UI com indicador de "digitando..." |
| 8 | **Baixa adoção por alunos** | Média | Médio | Welcome message configurável; UX intuitiva; feedback loop (👍/👎) para melhorar respostas |

---

## 17. Glossário

| Termo | Definição |
|-------|-----------|
| **RAG** | Retrieval-Augmented Generation — técnica que combina busca vetorial com geração de texto por LLM |
| **LangChain** | Framework Python para desenvolvimento de aplicações com LLMs, incluindo pipelines RAG |
| **LangGraph** | Extensão do LangChain para orquestração de fluxos conversacionais com grafos de estado |
| **FAISS** | Facebook AI Similarity Search — biblioteca para busca eficiente de vetores de alta dimensão |
| **Multi-Tenant** | Arquitetura onde uma única instância de software serve múltiplos clientes (tenants) isoladamente |
| **SaaS** | Software as a Service — modelo de distribuição de software via assinatura |
| **Chunking** | Processo de dividir documentos grandes em fragmentos menores para processamento e indexação |
| **Embedding** | Representação vetorial numérica de texto, usada para busca semântica |
| **Vector Store** | Banco de dados especializado em armazenar e buscar vetores (embeddings) |
| **System Prompt** | Instrução inicial enviada ao LLM que define personalidade, comportamento e restrições do agente |
| **CBV** | Class-Based View — padrão Django para implementar views como classes reutilizáveis |
| **Tenant** | Cada escola/infoprodutor que utiliza a plataforma, com dados isolados |
| **Token** | Unidade de processamento do LLM; aproximadamente 4 caracteres em inglês |
| **LGPD** | Lei Geral de Proteção de Dados — legislação brasileira de proteção de dados pessoais |
| **PBKDF2** | Password-Based Key Derivation Function 2 — algoritmo de hash de senhas usado pelo Django |
| **Infoprodutor** | Profissional que cria e comercializa produtos digitais educacionais (cursos online) |

---

> **Fim do documento**. Este PRD é a fonte de verdade para o desenvolvimento do Wine IA. Qualquer alteração deve ser versionada e aprovada pelo arquiteto responsável.

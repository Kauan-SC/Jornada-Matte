# Status do Projeto
from datetime import datetime, timedelta
from typing import ClassVar
from zoneinfo import ZoneInfo


class ProjectStatus:
    ACTIVE = "active"
    PAUSED = "paused"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

# --------------------------------------------------

# Etapas do Projeto (11 etapas da jornada)
class Etapas:
    ETAPA_1 = "etapa_1"      # Onboarding
    ETAPA_2 = "etapa_2"      # Aguardando Briefing
    ETAPA_3 = "etapa_3"      # Criar Esqueleto
    ETAPA_4 = "etapa_4"      # Reunião de Apresentação
    ETAPA_5 = "etapa_5"      # Em Desenvolvimento
    ETAPA_6 = "etapa_6"      # Teste Interno
    ETAPA_7 = "etapa_7"      # Teste Cliente
    ETAPA_8 = "etapa_8"      # Ajustes
    ETAPA_9 = "etapa_9"      # Em Produção
    ETAPA_10 = "etapa_10"    # Apresentação da Plataforma
    ETAPA_11 = "etapa_11"    # Acompanhamento

# --------------------------------------------------

# Pipelines (status das listas) do ClickUp
class ClickUpStatus:
    ONBOARDING = "ONBOARDING"
    AGUARDANDO_BRIEFING = "AGUARDANDO BRIEFING"
    CRIAR_ESQUELETO = "CRIAR ESQUELETO"
    REUNIAO_APRESENTACAO = "REUNIÃO DE APRESENTAÇÃO"
    EM_DESENVOLVIMENTO = "EM DESENVOLVIMENTO"
    TESTE_INTERNO = "TESTE INTERNO"
    TESTE_CLIENTE = "TESTE CLIENTE"
    AJUSTES = "AJUSTES"
    EM_PRODUCAO = "EM PRODUÇÃO"
    APRESENTACAO_PLATAFORMA = "APRESENTAÇÃO DA PLATAFORMA"
    ACOMPANHAMENTO = "ACOMPANHAMENTO"

# --------------------------------------------------

# Cargos dos Funcionários
class EmployeeRoles:
    DEV = "Desenvolvedor"
    GESTOR = "Gestor de Projetos"

# --------------------------------------------------

# ID dos Membros do ClickUp
class ClickUpMembers:
    # Founder
    PEDRO     = 72844227

    # Desenvolvedores
    ISAAC     = 111975410
    FELIPE    = 118035447

    # UI/UX
    MARCOS_EDUARDO  = 101717627

    # Gestor de Projetos
    KAUAN     = 111975463

    # Suporte
    ENZO      = 101721965

# --------------------------------------------------

# Mapeamento de Cargos/Responsáveis
class RoleAssignees:
    GESTOR: ClassVar[list[int]] = [ClickUpMembers.KAUAN]
    SUPORTE: ClassVar[list[int]] = [ClickUpMembers.ENZO]
    UI_UX: ClassVar[list[int]] = [ClickUpMembers.MARCOS_EDUARDO]
    DEVS: ClassVar[list[int]] = [
        ClickUpMembers.ISAAC,
        ClickUpMembers.FELIPE,
    ]

# --------------------------------------------------

# Obtém a data de vencimento no formato timestamp
def get_due_date(days: int) -> int:
    due = datetime.now(ZoneInfo("America/Sao_Paulo"))
    days_added = 0
    while days_added < days:
        due += timedelta(days=1)
        if due.weekday() < 5:  # 0=Seg ... 4=Sex, 5=Sab, 6=Dom
            days_added += 1
    return int(due.timestamp() * 1000)
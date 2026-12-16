from datetime import datetime
from zoneinfo import ZoneInfo

from constants import ClickUpStatus, Etapas, ProjectStatus, RoleAssignees, get_due_date
from core.database import supabase
from core.helpers import msg_error, notify_acompanhamento
from core.logger import get_logger
from integrations.clickup import create_task

logger = get_logger(__name__)

# ETAPA 1
# Onboarding do Cliente
# Responsável: Kauan
# Prazo: 1 Dia

def run(client_name: str, company_name: str) -> str | None:

    # Histórico do projeto no log
    notify_acompanhamento(f"{company_name} - Acabou de iniciar sua Jornada com a Matte")

    # Data de vencimento da tarefa, 1 dia a partir da criação
    data = get_due_date(1)

    # Criar a tarefa
    task = create_task(
        name=f"Onboarding do Cliente - {company_name}",
        status=ClickUpStatus.ONBOARDING,
        assignees=RoleAssignees.GESTOR,
        due_date=data
    )

    # Se a tarefa não for criada, logar o erro e retornar None
    if task is None:
        logger.error(msg_error("Etapa 1(Onboarding)", company_name, client_name, "Falha ao criar a tarefa *Onboarding do Cliente*"))
        return None

    task_id = task["id"]

# ----------------------------------------------------------------------------------------------------------------------------------------------

    # Salvar o projeto no Supabase
    try:
        supabase.table("projects").insert({
            "Nome_do_Cliente": client_name,
            "Nome_da_empresa": company_name,
            "task_id": task_id,
            "etapa_atual": Etapas.ETAPA_1,
            "status": ProjectStatus.ATIVO,
            "data_inicio": datetime.now(ZoneInfo("America/Sao_Paulo")).date().isoformat(),
        }).execute()

        logger.info(f"Projeto - {company_name} salvo no Supabase - Task-Id: {task_id}")

    except Exception as e:
        # Projeto já existe no ClickUp mas não foi persistido — o checker não vai conseguir avançar essa etapa sem ajuste manual no Supabase
        logger.error(msg_error("Etapa 1(Onboarding)", company_name, client_name, f"Falha ao salvar no Supabase: {e}", task_id))
        return None

    return task_id

from constants import ClickUpStatus, RoleAssignees, get_due_date
from core.helpers import msg_error
from core.logger import get_logger
from integrations.clickup import create_task

logger = get_logger(__name__)

# ETAPA 2
# Aguardando Briefing
# Responsável: Enzo
# Prazo: 3 Dias

# Cria a tarefa da etapa e retorna o task_id.
# O checker é quem atualiza o projeto (etapa e task_id) no Supabase.
def run(project: dict) -> str | None:
    company_name = project["Nome_da_empresa"]
    client_name = project["Nome_do_Cliente"]

    # Histórico do projeto no log
    logger.info(f"Etapa 2(Aguardando Briefing) Iniciada - {company_name}")

    # Data de Vencimento
    data = get_due_date(3)

    # Criar a tarefa
    task = create_task(
        name=f"Aguardando Briefing - {company_name}",
        status=ClickUpStatus.AGUARDANDO_BRIEFING,
        assignees=RoleAssignees.SUPORTE,
        due_date=data
    )

    # Se a tarefa não for criada, logar o erro e retornar None
    if task is None:
        logger.error(msg_error("Etapa 2(Aguardando Briefing)", company_name, client_name, "Falha ao criar a tarefa *Aguardando Briefing*"))
        return None

    return task["id"]

import random

from constants import ClickUpStatus, RoleAssignees, get_due_date
from core.helpers import msg_error
from core.logger import get_logger
from integrations.clickup import create_task

logger = get_logger(__name__)

# ETAPA 5
# Em Desenvolvimento
# Responsável: Desenvolvedores
# Prazo: 4 Dias

# Cria a tarefa da etapa e retorna o task_id.
# O checker é quem atualiza o projeto (etapa e task_id) no Supabase.
def run(project: dict) -> str | None:
    company_name = project["Nome_da_empresa"]
    client_name = project["Nome_do_Cliente"]

    # Histórico do projeto no log
    logger.info(f"Etapa 5(Em Desenvolvimento) Iniciada - {company_name}")

    # Data de Vencimento
    data = get_due_date(4)

    # Criar a tarefa
    task = create_task(
        name=f"Em Desenvolvimento - {company_name}",
        status=ClickUpStatus.A_DESENVOLVER,
        assignees=[random.choice(RoleAssignees.DEVS)],
        due_date=data
    )

    # Se a tarefa não for criada, logar o erro e retornar None
    if task is None:
        logger.error(msg_error("Etapa 5(Em Desenvolvimento)", company_name, client_name, "Falha ao criar a tarefa *Em Desenvolvimento*"))
        return None

    return task["id"]

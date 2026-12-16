from constants import ClickUpStatus, RoleAssignees, get_due_date
from core.helpers import msg_error
from core.logger import get_logger
from integrations.clickup import create_task

logger = get_logger(__name__)

# ETAPA 3
# Criar Esqueleto
# Responsável: Marcos
# Prazo: 1 Dia

# Cria a tarefa da etapa e retorna o task_id.
# O checker é quem atualiza o projeto (etapa e task_id) no Supabase.
def run(project: dict) -> str | None:
    company_name = project["Nome_da_empresa"]
    client_name = project["Nome_do_Cliente"]

    # Histórico do projeto no log
    logger.info(f"Etapa 3(Criar Esqueleto) Iniciada - {company_name}")

    # Data de Vencimento
    data = get_due_date(1)

    # Criar a tarefa
    task = create_task(
        name=f"Criar Esqueleto - {company_name}",
        status=ClickUpStatus.CRIAR_ESQUELETO,
        assignees=RoleAssignees.UI_UX,
        due_date=data
    )

    # Se a tarefa não for criada, logar o erro e retornar None
    if task is None:
        logger.error(msg_error("Etapa 3(Criar Esqueleto)", company_name, client_name, "Falha ao criar a tarefa *Criar Esqueleto*"))
        return None

    return task["id"]

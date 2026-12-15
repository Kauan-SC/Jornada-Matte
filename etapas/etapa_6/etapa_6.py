from constants import ClickUpStatus, get_due_date
from core.helpers import get_reviewer_dev, msg_error
from core.logger import get_logger
from integrations.clickup import create_task

logger = get_logger(__name__)

# ETAPA 6
# Testes/Revisão Interna
# Responsável: Outro desenvolvedor
# Prazo: 2 Dias

# Cria a tarefa da etapa e retorna o task_id.
# O checker é quem atualiza o projeto (etapa e task_id) no Supabase.
def run(project: dict) -> str | None:
    company_name = project["company_name"]
    client_name = project["client_name"]

    # Histórico do projeto no log
    logger.info(f"Etapa 6 Iniciada - {company_name}")

    # Obter o responsável pela criação da IA para atribuir a tarefa de revisão
    reviewer = get_reviewer_dev(project["task_id"])

    # Data de Vencimento
    data = get_due_date(2)

    # Criar a tarefa
    task = create_task(
        name=f"Testes/Revisão Interna - {company_name}",
        status=ClickUpStatus.TESTE_INTERNO,
        assignees=reviewer,
        due_date=data
    )

    # Se a tarefa não for criada, logar o erro e retornar None
    if task is None:
        logger.error(msg_error("Etapa 6", company_name, client_name, "Falha ao criar a tarefa *Testes/Revisão Interna*"))
        return None

    return task["id"]

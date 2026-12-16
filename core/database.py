from datetime import datetime
from typing import Any
from zoneinfo import ZoneInfo

from supabase import Client, create_client

from config import SUPABASE_KEY, SUPABASE_URL
from constants import ProjectStatus
from core.helpers import with_retry

# Supabase
supabase: Client = create_client(SUPABASE_URL, SUPABASE_KEY)

# ------------------------------------------------------------------------------

# Obtém todas as tarefas determinadas na etapa
@with_retry(max_attempts=2)
def get_active_projects_by_stage(stage: str) -> list[Any]:
    return (
        supabase.table("projects")
        .select("*")
        .eq("etapa_atual", stage)
        .eq("status", ProjectStatus.ATIVO)
        .execute()
        .data
    )

# Atualiza o status, ID e etapa do projeto
@with_retry(max_attempts=2)
def update_project(project_id: str, new_stage: str, new_task_id: str) -> None:
    data = {
        "etapa_atual": new_stage,
        "task_id": new_task_id,
    }
    supabase.table("projects").update(data).eq("id", project_id).execute()

# ------------------------------------------------------------------------------

# Marca o projeto como finalizado: sai da esteira (sem etapa e sem task_id) e registra a data de entrega
@with_retry(max_attempts=2)
def update_completed_project(project_id: str) -> None:
    data = {
        "etapa_atual": None,
        "task_id": None,
        "status": ProjectStatus.COMPLETO,
        "data_entrega": datetime.now(ZoneInfo("America/Sao_Paulo")).date().isoformat(),
    }
    supabase.table("projects").update(data).eq("id", project_id).execute()

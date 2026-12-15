import json
import time
import traceback

from core.logger import get_logger
from etapas.checker import run_all_checks
from etapas.etapa_1.etapa_1 import run

logger = get_logger(__name__)

headers = {
    "Acess-Control-Allow-Origin": "*",
    "Acess-Control-Allow-Headers": "Content-Type"
}

#  --------------------------------------------------------------------------

# Webhook
def webhook(event: dict, context: object) -> dict:

    try:
        body: dict = json.loads(event.get("body", "{}"))

        client_name: str = body["client_name"]
        company_name: str = body["company_name"]

        # A Etapa 1 já notifica o acompanhamento ao iniciar
        run(client_name, company_name)

        return {
            "statusCode": 200,
            "body": json.dumps({"Ok": True}),
        }

    except Exception as e:
        logger.error(f"Erro: {type(e).__name__}: {e}")
        logger.error(traceback.format_exc())
        # logger.error(f"Webhook com erro: {e}")
        return {
            "statusCode": 500,
            "body": json.dumps({"Error": str(e)}),
        }

#  --------------------------------------------------------------------------

MAX_TENTATIVAS = 3

# Verifica as tarefas concluídas e avança os projetos para a próxima etapa
def check_stages(event: dict, context: object) -> dict:

    for tentativa in range(1, MAX_TENTATIVAS + 1):

        try:
            run_all_checks()
            break
        except Exception as e:
            logger.error(f"Erro na verificação das etapas (tentativa {tentativa} de {MAX_TENTATIVAS})")

            if tentativa == MAX_TENTATIVAS:
                logger.error(f"Erro na verificação das etapas: {type(e).__name__}: {e}")
                logger.error(traceback.format_exc())
            else:
                time.sleep(3)

    return {"statusCode": 200, "body": json.dumps({"Ok": True})}

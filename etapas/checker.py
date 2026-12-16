from constants import Etapas
from core.helpers import checker, checker_final
from etapas.etapa_2.etapa_2 import run as run_etapa_2
from etapas.etapa_3.etapa_3 import run as run_etapa_3
from etapas.etapa_4.etapa_4 import run as run_etapa_4
from etapas.etapa_5.etapa_5 import run as run_etapa_5
from etapas.etapa_6.etapa_6 import run as run_etapa_6
from etapas.etapa_7.etapa_7 import run as run_etapa_7
from etapas.etapa_9.etapa_9 import run as run_etapa_9


# Verifica as tarefas concluídas e avança cada projeto para a próxima etapa.
# A Etapa 1 é criada pelo webhook, então o encadeamento começa na verificação dela.
def run_all_checks() -> None:
    checker(Etapas.ETAPA_1, Etapas.ETAPA_2, run_etapa_2)
    checker(Etapas.ETAPA_2, Etapas.ETAPA_3, run_etapa_3)
    checker(Etapas.ETAPA_3, Etapas.ETAPA_4, run_etapa_4)
    checker(Etapas.ETAPA_4, Etapas.ETAPA_5, run_etapa_5)
    checker(Etapas.ETAPA_5, Etapas.ETAPA_6, run_etapa_6)
    checker(Etapas.ETAPA_6, Etapas.ETAPA_7, run_etapa_7)
    checker(Etapas.ETAPA_7, Etapas.ETAPA_9, run_etapa_9)

    # Última etapa implementada: ao concluir, marca o projeto como Finalizado
    checker_final(Etapas.ETAPA_9)

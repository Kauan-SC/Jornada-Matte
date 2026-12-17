# Jornada Matte

Automação de onboarding pós-venda da Matte, executada como função serverless (AWS Lambda, via Serverless Framework).

Para cada cliente novo, a automação cria no ClickUp a tarefa de cada etapa da jornada, atribui o responsável e define o prazo. Um verificador periódico confere se a tarefa da etapa atual foi concluída e, quando foi, cria a tarefa da próxima etapa e atualiza o projeto no Supabase.

O objetivo é padronizar a implantação de CRM e IA de todo cliente novo, sem depender da memória do time.

---

## Como funciona

```
Webhook (POST /webhook)
        │
        ▼
   Etapa 1  ──►  cria a tarefa no ClickUp e salva o projeto no Supabase
        │
        ▼
Checker (a cada 10 min, seg a sex, 11h–21h UTC)
        │   para cada projeto ativo, a tarefa da etapa atual foi concluída?
        │   sim: cria a tarefa da próxima etapa e atualiza current_stage/task_id
        ▼
Etapas 2 → 3 → 4 → 5 → 6 → 7 → 9  ──►  projeto marcado como Finalizado
```

A Etapa 8 (Ajustes) e a Etapa 10 são conduzidas manualmente por enquanto. A Etapa 8 só existe se o cliente pedir ajustes depois da Primeira Entrega (Etapa 9).

### Funções Lambda ([handler.py](handler.py))

| Função | Gatilho | O que faz |
|---|---|---|
| `webhook` | `POST /webhook` com `client_name` e `company_name` | Inicia a jornada (Etapa 1). Retorna 500 se der exceção. |
| `check_stages` | Agendamento (`cron(0/10 11-21 ? * MON-FRI *)`) | Roda `run_all_checks()` com até 3 tentativas. |

---

## Etapas

| # | Etapa | Responsável | Prazo | Automação |
|---|---|---|---|---|
| 1 | Onboarding do Cliente | Gestor (Kauan) | 1 dia   | Sim |
| 2 | Aguardando Briefing   | Suporte (Enzo) | 3 dias  | Sim |
| 3 | Criar Esqueleto       | UI/UX (Marcos) | 1 dia   | Sim |
| 4 | Reunião de Apresentação | UI/UX (Marcos) | 2 dias | Sim |
| 5 | Em Desenvolvimento | Desenvolvedores | 4 dias | Sim |
| 6 | Testes/Revisão Interna | Outro desenvolvedor | 2 dias | Sim |
| 7 | Teste do Cliente | Suporte (Enzo) | 4 dias | Sim |
| 8 | Ajustes | — | — | Manual (só se houver ajustes após a Etapa 9) |
| 9 | Em Produção (Primeira Entrega) | UI/UX (Marcos) | 3 dias | Sim |
| 10 | Apresentação da Plataforma | — | — | Manual |

Os prazos contam apenas dias úteis (`get_due_date`). Responsáveis e IDs do ClickUp ficam em [constants.py](constants.py).

Ao concluir a Etapa 7 (Teste do Cliente), é criada a Etapa 9 (Primeira Entrega). Ao concluir a tarefa da Etapa 9, o projeto passa a `status = Finalizado`.

---

## Estrutura

```
handler.py              Funções Lambda (webhook e check_stages)
constants.py            Etapas, status do ClickUp, membros e prazos
config.py               Variáveis de ambiente
etapas/
  checker.py            run_all_checks(): encadeia as etapas
  etapa_N/etapa_N.py    run(): cria a tarefa da etapa N e devolve o task_id
core/
  database.py           Acesso ao Supabase (tabela projects)
  helpers.py            checker, checker_final, retry, notificações
  logger.py             Logger com envio de erros ao Discord
integrations/clickup.py Cliente da API do ClickUp
discord_logging/        Handler de logs para o Discord
ver_historico_webhook.py  Script auxiliar para consultar logs da Lambda
```

### Contrato de uma etapa

- Etapas 2 a 7 e 9: `run(project: dict) -> str | None`. Devolve o `task_id` da tarefa criada ou `None` se falhar. Quem atualiza o projeto no Supabase é o `checker`, não a etapa.
- Etapa 1: `run(client_name, company_name) -> str | None`. Cria a tarefa e insere o projeto no Supabase. Devolve `None` se falhar em qualquer um dos dois passos.

### Adicionar uma etapa

1. Criar `etapas/etapa_N/etapa_N.py` com `run(project)`.
2. Garantir que `Etapas.ETAPA_N` e o status em `ClickUpStatus` existem em [constants.py](constants.py).
3. Encadear em [etapas/checker.py](etapas/checker.py). Se for a última, usar `checker_final`.

---

## Banco de dados (Supabase)

Tabela `projects`, com um registro por cliente:

| Campo | Descrição |
|---|---|
| `id` | Identificador do projeto (uuid) |
| `Nome_do_Cliente`, `Nome_da_empresa` | Cliente e empresa |
| `tipo_de_empreendimento` | Segmento do cliente |
| `etapa_atual` | Etapa atual (`etapa_1` a `etapa_10`). Vazia em projetos Finalizados e Cancelados |
| `task_id` | Tarefa do ClickUp da etapa atual. Vazio em projetos Finalizados e Cancelados |
| `status` | `Ativo`, `Pausado`, `Cancelado` ou `Finalizado` |
| `data_inicio` | Data de início do projeto (assinatura do contrato). Na Etapa 1 recebe a data do dia |
| `data_entrega` | Preenchida ao finalizar o projeto |
| `Assinatura`, `assinante`, `data_assinatura_matte`, `data_assinatura_cliente` | Situação e datas da assinatura do contrato |
| `cnpj`, `cpf_contracter`, `cpf_subscriber`, `adress`, `phone`, `email`, `nationality` | Dados do contrato |

---

## Como rodar

1. Clone o repositório.
2. Copie `.env.example` para `.env` e preencha as variáveis. As obrigatórias, lidas em [config.py](config.py), são `CLICKUP_API_KEY`, `CLICKUP_TEAM_ID`, `CLICKUP_LIST_ID`, `SUPABASE_URL`, `SUPABASE_KEY` e `DISCORD_WEBHOOK_URL`. Opcional: `DISCORD_WEBHOOK_URL_ACOMPANHAMENTO`.
3. Instale as dependências: `pip install -r requirements.txt` (Python 3.11).
4. Para testar localmente, importe e chame as funções do `handler.py`, por exemplo `check_stages({}, None)`.

## Como dar Deploy

Windows (WSL)
- Abra o PowerShell modo admin
- Escreva: "wsl"
- Abrir pasta cd "/mnt/c/Personal/Programming/Python/Jornada Matte - Automação Python"
- Depois de "serverless deploy"

Linux
- cd ~/Pessoal/Code/Python/Jornada-Matte
- npx serverless deploy

O deploy usa o perfil AWS `matte` e a região `us-east-1`, definidos em [serverless.yml](serverless.yml).

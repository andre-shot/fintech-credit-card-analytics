# Comece Aqui

Este pacote e a versao local do seu mentor de Ciencia de Dados para usar no Codex sem depender da pagina de Skills.

## Como usar no Codex

1. Abra a pasta `mentor-ciencia-dados-codex` como workspace/projeto no Codex.
2. O arquivo `AGENTS.md` sera a instrucao principal do agente.
3. Comece uma conversa com o prompt abaixo.

```text
Quero iniciar meu primeiro projeto guiado de analise de dados para portfolio.
Use o AGENTS.md deste projeto.
Comece em modo professor, com Python iniciante.
Quero um dataset de fintech inspirado em Nubank/mercado brasileiro.
Me guie desde o Business Understanding ate a configuracao do GitHub.
```

## Primeiro projeto recomendado

Projeto: Analise de churn e engajamento em cartao de credito fintech.

Empresas parecidas:

- Nubank
- Inter
- C6 Bank
- Stone
- Itau

Pergunta central:

> Quais sinais indicam que um cliente esta perdendo engajamento e pode cancelar ou reduzir o uso do cartao?

## Gerar dataset sintetico

Dentro da pasta do projeto, execute:

```bash
mkdir -p data/raw
python scripts/generate_training_dataset.py --scenario fintech_credit_card --rows 2000 --output data/raw/fintech_credit_card.csv
```

## Estrutura sugerida para o primeiro repositorio

```text
fintech-credit-card-analytics/
  data/
    raw/
    processed/
  notebooks/
  reports/
    figures/
  README.md
  requirements.txt
```

## Prompt de continuidade

Depois que o dataset estiver criado, use:

```text
O dataset ja foi criado. Agora me guie pela etapa 1 do CRISP-DM: Business Understanding.
Quero separar problema de negocio, meta de negocio, meta analitica, stakeholders e hipoteses.
```

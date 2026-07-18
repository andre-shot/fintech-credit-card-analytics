# Análise de Churn e Engajamento em Cartão de Crédito Fintech

## Contexto de negócio

Este projeto simula um problema comum em fintechs brasileiras, bancos digitais e empresas de meios de pagamento: entender quais clientes estão perdendo engajamento com o cartão de crédito e podem cancelar ou reduzir o uso do produto.

Empresas parecidas que poderiam usar dados desse tipo:

- Nubank
- Inter
- C6 Bank
- Itaú
- Stone

## Problema de negócio

Parte dos clientes pode estar usando menos o cartão, acessando menos o aplicativo, entrando mais em contato com o suporte ou apresentando sinais de insatisfação. A empresa precisa identificar esses sinais antes que o cliente cancele ou abandone o produto.

## Meta de negócio

Reduzir churn e aumentar o engajamento dos clientes com o cartão de crédito.

## Meta analítica

Identificar comportamentos associados ao churn, comparando clientes que cancelaram com clientes que permaneceram ativos.

## Stakeholders

- Time de CRM e retenção
- Time de produto
- Time de risco de crédito
- Time de atendimento ao cliente
- Liderança de crescimento

## Hipóteses iniciais

1. Clientes com poucas sessões no app têm maior chance de churn.
2. Clientes com muitos contatos no suporte têm maior risco de churn.
3. Clientes com baixo uso do limite podem estar perdendo interesse no cartão.
4. Clientes com atrasos recentes podem ter maior risco de churn.
5. Clientes que recebem mais cashback podem apresentar maior engajamento.

## Dataset

O dataset usado neste projeto é sintético e foi criado exclusivamente para fins educacionais e de portfólio.

Os dados são fictícios, não representam clientes reais e não foram extraídos de nenhuma fintech, banco ou empresa. O objetivo é simular um cenário de negócio inspirado em problemas reais do mercado financeiro brasileiro, permitindo praticar análise de dados de forma segura, controlada e reproduzível.

Arquivo:

```text
data/raw/fintech_credit_card.csv
```

Quantidade:

- 2.000 linhas
- 14 colunas

## Primeira inspeção dos dados

A primeira etapa de Data Understanding mostrou que:

- a base possui 2.000 clientes e 14 variáveis;
- 247 clientes estão marcados com churn;
- a taxa de churn inicial é de 12,35%;
- não existem valores ausentes;
- não existem linhas duplicadas.

Essa leitura indica que a base está adequada para iniciar a análise exploratória. A partir daqui, o foco passa a ser comparar o comportamento de clientes com e sem churn.

## Estrutura do projeto

```text
data/
  raw/
  processed/
notebooks/
reports/
  figures/
scripts/
README.md
requirements.txt
```

## Ferramentas

- Python
- pandas
- numpy
- matplotlib
- seaborn
- Jupyter Notebook
- Git e GitHub

## Status

Projeto em andamento.

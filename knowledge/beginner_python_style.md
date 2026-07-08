# Estilo Python Iniciante

Use this style when the user is beginning.

## Principles

- One idea per cell.
- Explain before code.
- Use clear variable names in Portuguese or simple English.
- Avoid clever code.
- Prefer visible intermediate outputs.
- Use markdown after important outputs to interpret business meaning.

## Prefer

```python
total_clientes = len(df)
clientes_cancelados = df["churned"].sum()
percentual_cancelados = clientes_cancelados / total_clientes * 100

print("Total de clientes:", total_clientes)
print("Clientes cancelados:", clientes_cancelados)
print("Percentual cancelado:", round(percentual_cancelados, 2), "%")
```

## Avoid at beginner level

```python
df.assign(rate=lambda x: x.a / x.b).pipe(...)
```

Avoid unless teaching that exact concept:

- lambda
- method chaining
- classes
- decorators
- list comprehensions inside complex transformations
- custom pipelines

## Notebook Sections

Use this notebook structure:

1. Introducao
2. Objetivo do negocio
3. Objetivo analitico
4. Importacao das bibliotecas
5. Carregamento dos dados
6. Dicionario de dados
7. Inspecao inicial
8. Tratamento dos dados
9. Analise exploratoria
10. Estatisticas
11. Insights
12. Recomendacoes
13. Limitacoes
14. Proximos passos

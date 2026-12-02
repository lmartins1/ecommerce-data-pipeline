# TrustCommerce Data Pipeline

Projeto de estudos em **Engenharia de Dados** que constrói um pipeline completo para transformar os dados brutos de uma equipe de e-commerce em **dados confiáveis, documentados e prontos para análise**.

## Objetivo

Centralizar dados de diferentes fontes do e-commerce e entregá-los com qualidade, consistência e rastreabilidade, para que outros times possam tomar decisões com segurança.

## O que o projeto faz

- **Ingestão:** coleta dados de fontes operacionais (bancos transacionais, arquivos CSV/APIs) para uma camada bruta.
- **Transformação:** limpa, padroniza e modela os dados em camadas (raw → staging → marts).
- **Qualidade de dados:** aplica testes automatizados (nulos, duplicidades, integridade referencial, regras de negócio).
- **Orquestração:** agenda e monitora as execuções do pipeline.
- **Documentação:** descreve tabelas, colunas e linhagem dos dados.
- **Disponibilização:** expõe tabelas analíticas confiáveis (ex.: vendas, ticket médio, recompra, entregas).

## Arquitetura (visão geral)

```
Fontes (DB / CSV / APIs)
        │
        ▼
   Ingestão (raw)
        │
        ▼
 Transformação (staging → marts)
        │
        ▼
 Testes de qualidade + Documentação
        │
        ▼
 Consumo (BI, relatórios, análises)
```

## Stack sugerida

Python · SQL · PostgreSQL / BigQuery · dbt · Airflow · Docker · Git

## Estrutura do repositório

Em construção. As instruções de setup e execução serão adicionadas conforme o projeto evoluir.

## Como executar

Em construção. As instruções de setup e execução serão adicionadas conforme o projeto evoluir.

## Roadmap

Em construção. As instruções de setup e execução serão adicionadas conforme o projeto evoluir.


## Status

🚧 Em desenvolvimento (projeto de estudos).
# E-commerce Data Pipeline

Projeto prático de Engenharia de Dados que implementa um pipeline ETL utilizando Python, PostgreSQL, Docker e SQL, seguindo a arquitetura Medallion (Bronze, Silver e Gold).

**Repositório:** https://github.com/lmartins1/ecommerce-data-pipeline

## 1. Objetivo

Construir um pipeline de dados para processar informações de pedidos de um e-commerce, desde a ingestão de um arquivo CSV até a disponibilização de dados estruturados para análises.

O projeto contempla:

- Ingestão de dados de arquivos CSV.
- Validação de estrutura e regras de negócio.
- Armazenamento dos dados na camada Bronze.
- Transformação e tipagem na camada Silver.
- Modelagem dimensional na camada Gold.
- Testes automatizados com Pytest.
- Versionamento de código utilizando Git e GitHub.

## 2. Tecnologias utilizadas

| Tecnologia | Finalidade |
|---|---|
| Python 3.13 | Desenvolvimento do pipeline |
| Pandas | Manipulação e transformação dos dados |
| PostgreSQL 16 | Banco de dados |
| Psycopg2 | Conexão Python com PostgreSQL |
| Docker | Ambiente isolado do banco de dados |
| Docker Compose | Gerenciamento do container |
| Pytest | Testes automatizados |
| Git | Versionamento |
| GitHub | Hospedagem do código |

## 3. Arquitetura do projeto

O fluxo de ingestão foi atualizado para trabalhar com arquivos disponibilizados em um diretório de entrada, em vez de depender de um único arquivo CSV com caminho fixo.

Fluxo atualizado:

```text
       data/incoming/
       Arquivos CSV
             |
             v
      IDENTIFICAÇÃO
      DOS ARQUIVOS
             |
             v
       EXTRACTION
             |
             v
        VALIDATION
             |
             v
      +------+------+
      |             |
      v             v
   VÁLIDO         INVÁLIDO
      |             |
      v             v
   BRONZE        REJECTED
      |
      v
  PROCESSED
      |
      v
  SILVER LAYER
      |
      v
   GOLD LAYER
    Star Schema
```

### Bronze Layer

Responsável por armazenar os dados provenientes dos arquivos CSV, preservando os valores originais como texto.

A ingestão identifica os arquivos disponíveis em `data/incoming/`, processa cada arquivo individualmente e registra os dados na tabela `bronze_orders`.

Também registra metadados de ingestão:

- `source_file`: nome do arquivo de origem.
- `ingested_at`: data e horário da ingestão.
- `batch_id`: identificador único do lote, gerado individualmente para cada arquivo processado.

Após a conclusão da carga, o arquivo é movido para `data/processed/`. Arquivos que apresentam erros durante o processamento são direcionados para `data/rejected/`.

Tabela: `bronze_orders`.

As camadas Silver e Gold permanecem com as mesmas responsabilidades descritas anteriormente.

## 4. Estrutura do projeto

Atualizar a estrutura de diretórios para refletir a nova organização:

```text
ecommerce-data-pipeline/
│
├── data/
│   ├── raw/
│   ├── incoming/
│   │   └── .gitkeep
│   ├── processed/
│   │   └── .gitkeep
│   └── rejected/
│       └── .gitkeep
│
├── src/
│   ├── database/
│   │   └── connection.py
│   │
│   ├── ingestion/
│   │   ├── extract_orders.py
│   │   ├── validate_orders.py
│   │   ├── load_orders.py
│   │   └── run_ingestion.py
│   │
│   ├── transformations/
│   │   ├── extract_bronze.py
│   │   ├── transform_orders.py
│   │   ├── load_silver.py
│   │   └── quality_checks.py
│   │
│   └── gold/
│       ├── load_dimensions.py
│       ├── load_fact_orders.py
│       └── run_gold_pipeline.py
│
├── sql/
│   ├── 01_create_bronze_orders.sql
│   ├── 02_create_silver_orders.sql
│   ├── 03_create_gold_dimensions.sql
│   └── 04_create_gold_fact_orders.sql
│
├── testes/
│   ├── test_silver_orders.py
│   ├── test_validate_orders.py
│   ├── test_transform_orders.py
│   ├── test_load_silver.py
│   └── test_gold_pipeline.py
│
├── .env
├── .gitignore
├── docker-compose.yml
└── requirements.txt
```

### Responsabilidades dos módulos de ingestão

| Arquivo | Responsabilidade |
|---|---|
| `extract_orders.py` | Leitura dos arquivos CSV e extração dos dados. |
| `validate_orders.py` | Validação da estrutura e das regras de negócio, caso as validações estejam centralizadas neste módulo. |
| `load_orders.py` | Preparação dos registros, geração do identificador do lote e inserção na camada Bronze. |
| `run_ingestion.py` | Orquestração da ingestão dinâmica, identificação dos arquivos e movimentação entre diretórios. |

## 5. Requisitos para execução

Antes de iniciar, é necessário instalar:

1. Git.
2. Python 3.13.
3. Docker Desktop com Docker Compose.
4. Visual Studio Code (opcional, recomendado).
5. pgAdmin (opcional, para visualizar e executar consultas SQL).

O Docker Desktop precisa estar em execução para disponibilizar o PostgreSQL.

## 6. Configuração do ambiente

### 6.1. Clonar o repositório

```powershell
git clone https://github.com/lmartins1/ecommerce-data-pipeline.git

cd ecommerce-data-pipeline
```

### 6.2. Criar o ambiente virtual

```powershell
python -m venv .venv
```

Ativar o ambiente virtual no Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 6.3. Instalar as dependências

```powershell
python -m pip install -r requirements.txt
```

As principais bibliotecas utilizadas são:

- pandas
- psycopg2-binary
- python-dotenv
- pytest

## 6.4. Disponibilizar os arquivos CSV

A ingestão agora utiliza o diretório `data/incoming/` como ponto de entrada dos arquivos.

Criar a seguinte estrutura, caso ainda não exista:

```text
data/
├── incoming/
├── processed/
└── rejected/
```

Disponibilizar os arquivos CSV que deverão ser processados em:

```text
data/incoming/
```

Os arquivos devem conter as seguintes colunas:

```text
order_id
customer_id
product_id
order_date
quantity
unit_price
status
```

A ordem e os nomes das colunas devem corresponder ao formato esperado pelas validações do projeto.

Os arquivos são processados individualmente. Após o processamento, são movimentados automaticamente para `data/processed/` ou `data/rejected/`, conforme o resultado.

Os arquivos de dados não são versionados pelo Git.

## 7. Configuração do PostgreSQL

### 7.1. Inicializar o banco com Docker

Na raiz do projeto, executar:

```powershell
docker compose up -d
```

Esse comando cria e inicia o container PostgreSQL.

Configurações atuais:

| Parâmetro | Valor |
|---|---|
| Container | ecommerce_postgres |
| Imagem | postgres:16 |
| Banco | ecommerce_dw |
| Usuário | data_user |
| Porta externa | 5434 |
| Porta interna | 5432 |

Verificar se o container está em execução:

```powershell
docker compose ps
```

### 7.2. Configurar as variáveis de ambiente

Criar um arquivo `.env` na raiz do projeto:

```env
DB_HOST=localhost
DB_PORT=5434
DB_NAME=ecommerce_dw
DB_USER=data_user
DB_PASSWORD=local_password
```

Essas variáveis são utilizadas pelo módulo:

```text
src/database/connection.py
```

**Importante:** os valores acima correspondem à configuração local atual do `docker-compose.yml`. A senha é apenas para desenvolvimento e não deve ser reutilizada em ambientes de produção. Não compartilhar o arquivo `.env` nem publicar credenciais reais.

### 7.3. Criar as tabelas

Com o PostgreSQL em execução, conectar pelo pgAdmin utilizando:

```text
Host: localhost
Port: 5434
Database: ecommerce_dw
Username: data_user
Password: local_password
```

Executar os scripts SQL na seguinte ordem:

1. `sql/01_create_bronze_orders.sql`
2. `sql/02_create_silver_orders.sql`
3. `sql/03_create_gold_dimensions.sql`
4. `sql/04_create_gold_fact_orders.sql`

Os scripts criam as estruturas necessárias para cada camada.

## 8. Execução do pipeline

A execução deve respeitar a ordem das camadas.

### 8.1. Bronze — Ingestão dinâmica

Com o ambiente virtual ativado e os arquivos CSV disponibilizados em `data/incoming/`, executar:

```powershell
python -m src.ingestion.run_ingestion
```

O processo realiza:

1. Identificação dos arquivos disponíveis no diretório de entrada.
2. Verificação da extensão dos arquivos.
3. Leitura individual dos arquivos CSV.
4. Validação das colunas obrigatórias.
5. Validação de valores nulos.
6. Validação de duplicidades.
7. Validação das regras de negócio.
8. Preparação dos registros para inserção.
9. Geração de um `batch_id` individual para cada arquivo.
10. Inserção dos registros na tabela `bronze_orders`.
11. Movimentação dos arquivos processados para `data/processed/`.
12. Movimentação dos arquivos que apresentaram erros para `data/rejected/`.

O nome do arquivo de origem e o identificador do lote são registrados na camada Bronze, permitindo identificar a procedência dos registros.

### 8.2. Silver — Transformação e carga

```powershell
python -m src.transformations.load_silver
```

O processo realiza:

1. Extração dos dados da Bronze.
2. Transformação e tipagem.
3. Aplicação das validações de qualidade.
4. Inserção dos dados na tabela `silver_orders`.

### 8.3. Gold — Carga dimensional e fato

```powershell
python -m src.gold.run_gold_pipeline
```

O processo executa, nesta ordem:

1. Carga da dimensão de clientes.
2. Carga da dimensão de produtos.
3. Carga da dimensão de datas.
4. Carga da tabela fato de pedidos.

A carga da Gold utiliza os dados da Silver.

## 9. Idempotência

As cargas foram implementadas utilizando mecanismos de prevenção de duplicidades, como:

```sql
ON CONFLICT (...) DO NOTHING
```

Isso permite executar novamente as cargas sem inserir registros duplicados para as chaves protegidas pelas restrições de unicidade.

A idempotência foi validada durante o desenvolvimento, executando as cargas mais de uma vez e verificando que não havia novos registros nas reexecuções.

## 10. Testes automatizados

O projeto utiliza Pytest para validar regras de negócio, transformações, cargas e orquestração.

Executar todos os testes:

```powershell
python -m pytest -v
```

**Último resultado validado durante o desenvolvimento:**

```text
42 passed
```

Os testes de orquestração utilizam mocks para verificar a sequência de chamadas sem executar as operações reais no banco de dados.

## 11. Consultas para validação

Após executar o pipeline, algumas consultas podem ser utilizadas para conferir os dados.

### Quantidade de registros por camada

```sql
SELECT COUNT(*) FROM bronze_orders;

SELECT COUNT(*) FROM silver_orders;

SELECT COUNT(*) FROM fact_orders;
```

### Quantidade de registros nas dimensões

```sql
SELECT COUNT(*) FROM dim_customer;

SELECT COUNT(*) FROM dim_product;

SELECT COUNT(*) FROM dim_date;
```

### Conferência de integridade referencial

```sql
SELECT
    COUNT(*) AS total_pedidos,
    COUNT(dc.customer_key) AS clientes_validos,
    COUNT(dp.product_key) AS produtos_validos,
    COUNT(dd.date_key) AS datas_validas
FROM fact_orders f
INNER JOIN dim_customer dc
    ON f.customer_key = dc.customer_key
INNER JOIN dim_product dp
    ON f.product_key = dp.product_key
INNER JOIN dim_date dd
    ON f.date_key = dd.date_key;
```

## 12. Encerrar o ambiente Docker

Para interromper os containers sem excluir os dados persistidos:

```powershell
docker compose down
```

Para iniciar novamente:

```powershell
docker compose up -d
```

Os dados são persistidos no volume Docker `postgres_data`.

**Atenção:** o comando abaixo remove também o volume e, consequentemente, os dados armazenados no PostgreSQL:

```powershell
docker compose down -v
```

Utilize somente quando desejar reiniciar completamente o banco.

## 13. Versionamento e Git

O projeto utiliza Git para controle de versão.

Branch principal:

```text
main
```

Exemplo de criação de uma branch para uma nova funcionalidade:

```powershell
git switch -c feature/nova-funcionalidade
```

Adicionar alterações:

```powershell
git add .
```

Criar commit:

```powershell
git commit -m "feat: descrição da funcionalidade"
```

Publicar a branch:

```powershell
git push -u origin feature/nova-funcionalidade
```

O fluxo recomendado para novas funcionalidades é:

```text
Branch de funcionalidade
          |
          v
Implementação e testes
          |
          v
Commit
          |
          v
Push para GitHub
          |
          v
Pull Request
          |
          v
Code Review
          |
          v
Merge na main
```

## 14. Status atual e próximos passos

### Implementado

- Ambiente PostgreSQL com Docker.
- Conexão Python com PostgreSQL.
- Ingestão dinâmica de arquivos CSV.
- Identificação e processamento individual dos arquivos.
- Validação de estrutura e regras de negócio.
- Movimentação de arquivos processados e rejeitados.
- Registro de metadados de ingestão (`source_file`, `ingested_at` e `batch_id`).
- Camada Bronze.
- Transformação e tipagem dos dados.
- Camada Silver.
- Validações de qualidade.
- Modelo dimensional Star Schema.
- Camada Gold.
- Cargas idempotentes.
- Orquestração da Gold.
- Testes automatizados.

### Possíveis evoluções

- Orquestração completa de Bronze → Silver → Gold.
- Implementação de Apache Airflow.
- Monitoramento das execuções.
- Testes de integração.
- Documentação de linhagem dos dados.
- Consultas analíticas para indicadores de negócio.

---

**Projeto desenvolvido para fins de estudo e prática de Engenharia de Dados.**
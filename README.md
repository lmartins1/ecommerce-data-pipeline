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

O pipeline utiliza três camadas:

```text
             orders.csv
                  |
                  v
         EXTRACTION + VALIDATION
                  |
                  v
             BRONZE LAYER
          Dados em formato bruto
                  |
                  v
          TRANSFORMATION
       Limpeza, tipagem e qualidade
                  |
                  v
              SILVER LAYER
          Dados estruturados
                  |
                  v
          DIMENSIONAL MODELING
                  |
                  v
               GOLD LAYER
             Star Schema
                  |
          +-------+-------+
          |               |
          v               v
    DIMENSIONS          FACT
    dim_customer      fact_orders
    dim_product
    dim_date
```

### Bronze Layer

Responsável por armazenar os dados provenientes do CSV, preservando os valores originais como texto.

Também registra metadados de ingestão:

- `source_file`: arquivo de origem.
- `ingested_at`: data e horário da ingestão.
- `batch_id`: identificador único do lote.

Tabela: `bronze_orders`.

### Silver Layer

Responsável pela limpeza, padronização e tipagem dos dados.

Principais transformações:

- Conversão dos identificadores para inteiros.
- Conversão de `order_date` para data.
- Conversão de `unit_price` para valor numérico.
- Validação de regras de qualidade.
- Prevenção de duplicidades.

Tabela: `silver_orders`.

### Gold Layer

Responsável por disponibilizar os dados em um modelo dimensional, utilizando Star Schema.

Dimensões:

- `dim_customer`: informações identificadoras dos clientes.
- `dim_product`: informações identificadoras dos produtos.
- `dim_date`: atributos relacionados às datas.

Tabela fato:

- `fact_orders`: registra os pedidos e suas métricas.

A tabela fato possui relacionamento com as três dimensões por meio de chaves estrangeiras.

Sua granularidade é de uma linha por pedido.

**Observação:** pedidos cancelados também permanecem na tabela fato. Para análises de faturamento efetivo, deve-se filtrar `status = 'completed'`.

## 4. Estrutura do projeto

```text
ecommerce-data-pipeline/
│
├── data/
│   └── raw/
│       └── orders.csv
│
├── src/
│   ├── database/
│   │   └── connection.py
│   │
│   ├── ingestion/
│   │   ├── extract_orders.py
│   │   ├── validate_orders.py
│   │   └── load_orders.py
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

### 6.4. Disponibilizar o arquivo CSV

Criar a seguinte estrutura, caso ainda não exista:

```text
data/
└── raw/
    └── orders.csv
```

O arquivo precisa ser fornecido separadamente, pois os arquivos de dados estão excluídos do versionamento Git.

O CSV deve conter as seguintes colunas:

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

### 8.1. Bronze — Ingestão

```powershell
python -m src.ingestion.load_orders
```

O processo realiza:

1. Leitura do arquivo CSV.
2. Validação das colunas.
3. Validação de valores nulos.
4. Validação de duplicidades.
5. Validação de regras de negócio.
6. Inserção dos registros na tabela `bronze_orders`.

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
- Ingestão e validação dos dados.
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
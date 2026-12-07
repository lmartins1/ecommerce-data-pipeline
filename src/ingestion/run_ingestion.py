from pathlib import Path
from src.ingestion.extract_orders import extract_orders
from src.ingestion.load_orders import generate_batch_id, insert_orders, prepare_orders


# Localização do projeto
BASE_DIR = Path(__file__).resolve().parents[2]

pasta_incoming = BASE_DIR / "data" / "incoming"
pasta_processed = BASE_DIR / "data" / "processed"
pasta_rejected = BASE_DIR / "data" / "rejected"

# Apenas na pasta atual
arquivos_csv = sorted(pasta_incoming.iterdir())

for arquivos in arquivos_csv:
    
    nome_arquivo = arquivos.name

    try:

        extensao_arquivo = arquivos.suffix

        if extensao_arquivo.lower() != ".csv":
            raise ValueError(f"Extensão incorreta ({extensao_arquivo}). Esperado: .csv")
            
        df = extract_orders(arquivos)
        records = prepare_orders(df)   
        qtd = len(records)
        batch_id = generate_batch_id()
        insert_orders(records, batch_id, nome_arquivo)

        processed = pasta_processed / nome_arquivo   
        arquivos.rename(processed)


        print(f"Arquivo : {nome_arquivo}")
        print(f"Quantidade: {qtd}")

    except Exception as e:        

        rejected = pasta_rejected / nome_arquivo   
        arquivos.rename(rejected)  
        print(f"Erro ao processar {nome_arquivo}: {type(e).__name__} - {e}") 

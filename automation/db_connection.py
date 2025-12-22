import psycopg2
from psycopg2 import OperationalError
from config import DB_CONFIG

def get_connection():
    conn = None
    try:
        # Tenta estabelecer a conexão
        conn = psycopg2.connect(**DB_CONFIG)
        
        # Se chegou até aqui, a conexão foi bem-sucedida
        print("✅ Conexão com o PostgreSQL bem-sucedida!")
        
        return conn
        
    except OperationalError as e:
        # Captura e trata erros operacionais (como falha na conexão)
        print(f"❌ O erro '{e}' ocorreu ao tentar conectar ao banco de dados.")
        
        # Opcional: Retornar None ou levantar uma exceção
        return None 
    except Exception as e:
        # Captura outras exceções inesperadas
        print(f"❌ Ocorreu um erro inesperado: {e}")
        return None

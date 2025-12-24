import os
from sqlalchemy import create_engine
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

def get_engine():
    try:
        user = os.getenv("DB_USER")
        password = os.getenv("DB_PASSWORD")
        host = os.getenv("DB_HOST")
        port = os.getenv("DB_PORT")
        db = os.getenv("DB_NAME")

        # Validação explícita (nível sênior)
        if not all([user, password, host, port, db]):
            raise ValueError("Variáveis de ambiente do banco incompletas.")

        # Garante que a senha é string e segura para URL
        password = quote_plus(str(password))

        database_url = (
            f"postgresql+psycopg2://{user}:{password}@{host}:{port}/{db}"
        )

        engine = create_engine(database_url)
        print("✅ Conexão via SQLAlchemy (Engine) bem-sucedida!")
        return engine

    except Exception as e:
        print(f"❌ Erro ao criar engine: {e}")
        return None

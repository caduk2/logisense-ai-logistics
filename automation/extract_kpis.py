import pandas as pd
from db_connection import get_engine

QUERY = "SELECT * FROM logistics_kpis_summary;"

def extract_kpis():
    engine = get_engine()
    if not engine:
        return None

    try:
        df = pd.read_sql(QUERY, engine)
        print("✅ KPIs extraídos com sucesso!")
        return df

    except Exception as e:
        print(f"❌ Erro ao extrair KPIs: {e}")
        return None

if __name__ == "__main__":
    kpis = extract_kpis()
    if kpis is not None:
        print(kpis)

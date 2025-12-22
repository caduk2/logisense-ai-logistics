import pandas as pd
from db_connection import get_connection

QUERY = "SELECT * FROM logistics_kpis_summary;"

def extract_kpis():
    conn = get_connection()
    df = pd.read_sql(QUERY, conn)
    conn.close()
    return df

if __name__ == "__main__":
    kpis = extract_kpis()
    print(kpis)

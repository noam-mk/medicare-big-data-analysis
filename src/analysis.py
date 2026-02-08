from .bigquery_client import get_bigquery_client
from .queries import TOP_STATES_QUERY

def run_analysis():
    print("🚀 Démarrage de l'analyse BigQuery...")
    client = get_bigquery_client()
    df = client.query(TOP_STATES_QUERY).to_dataframe()

    print("✅ Requête exécutée")
    print("📊 Aperçu des résultats :")
    print(df.head())

if __name__ == "__main__":
    run_analysis()


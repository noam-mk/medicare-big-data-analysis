from .bigquery_client import get_bigquery_client
from .queries import TOP_STATES_QUERY
import os

def run_analysis():
    print("🚀 Lancement de l’analyse BigQuery")

    client = get_bigquery_client()
    df = client.query(TOP_STATES_QUERY).to_dataframe()

    print("\n📊 Aperçu des résultats :")
    print(df)

    # Création dossier results
    os.makedirs("data/results", exist_ok=True)

    output_path = "data/results/top_states_avg_payment.csv"
    df.to_csv(output_path, index=False)

    print(f"\n✅ Résultats sauvegardés dans : {output_path}")

if __name__ == "__main__":
    run_analysis()


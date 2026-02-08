import pandas as pd
import matplotlib.pyplot as plt
import os

def plot_top_states():
    # Charger les résultats
    csv_path = "data/results/top_states_avg_payment.csv"
    df = pd.read_csv(csv_path)

    # Création du graphique
    plt.figure(figsize=(10, 6))
    plt.bar(df["provider_state"], df["avg_payment"])
    plt.xlabel("État")
    plt.ylabel("Paiement moyen Medicare")
    plt.title("Top 10 des États par paiement moyen Medicare")
    plt.xticks(rotation=45)
    plt.tight_layout()

    # Sauvegarde
    output_path = "data/results/top_states_avg_payment.png"
    plt.savefig(output_path)
    plt.close()

    print(f"📊 Graphique sauvegardé dans : {output_path}")

if __name__ == "__main__":
    plot_top_states()

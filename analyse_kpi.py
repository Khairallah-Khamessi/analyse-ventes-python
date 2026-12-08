# Données des ventes mensuelles (en Dinars Tunisiens)
ventes_mensuelles = {
    "Janvier": 12500,
    "Février": 14200,
    "Mars": 11800,
    "Avril": 16400,
    "Mai": 15900,
    "Juin": 18100
}

def analyser_ventes(donnees):
    total_ca = sum(donnees.values())
    moyenne_ca = total_ca / len(donnees)
    meilleur_mois = max(donnees, key=donnees.get)
    pire_mois = min(donnees, key=donnees.get)

    print("=== RAPPORT D'ANALYSE DES VENTES ===")
    print(f"Chiffre d'affaires total : {total_ca} TND")
    print(f"Moyenne mensuelle : {moyenne_ca:.2f} TND")
    print(f"Meilleur mois : {meilleur_mois} ({donnees[meilleur_mois]} TND)")
    print(f"Mois le plus faible : {pire_mois} ({donnees[pire_mois]} TND)")

if __name__ == "__main__":
    analyser_ventes(ventes_mensuelles)

import pandas as pd
import re

# Charger le CSV
df = pd.read_csv("Rap.csv")

# Fonction de nettoyage
def nettoyer_intro(texte):
    if pd.isna(texte):
        return texte
    # Trouver où commencent vraiment les paroles (après "Lyrics\n")
    match = re.search(r'Lyrics\s*\n', texte)
    if match:
        # Garder tout ce qui vient après ce point
        return texte[match.end():].strip()
    else:
        return texte.strip()

# Appliquer à la colonne contenant les textes
df['text'] = df['text'].apply(nettoyer_intro)

# Sauvegarder
df.to_csv("rap_nettoye.csv", index=False)

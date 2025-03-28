import os 
import pandas as pd
import hdbscan
import plotly.express as px
from sklearn.decomposition import PCA
import umap
import numpy as np

def load_data(filename, text_column="text"):
    df = pd.read_csv(filename) # charger le fichier CSV
    if text_column not in df.columns: # vérifier si la colonne existe
        raise ValueError(f"Colonne '{text_column}' introuvable dans les colonnes suivantes : {list(df.columns)}") 
    df = df.dropna(subset=[text_column]) # supprimer les lignes où la colonne texte est NaN
    df[text_column] = df[text_column].astype(str) # convertir la colonne en str
    df["text"] = df[text_column]  # normalisation du nom de colonne
    df["clean_text"] = df["text"].apply(pretrait_text) # nettoyage des textes
    return df

def reduce_dimension(embeddings, n, method="pca"):
    if method == "pca":
        pca = PCA(n) # réduction de dimension avec PCA
        return pca.fit_transform(embeddings) 
    elif method == "umap":
        return umap.UMAP(n, metric='cosine').fit_transform(embeddings)

# Clustering avec HDBSCAN
def hdbscan_clustering(embeddings, min):
    clusterer = hdbscan.HDBSCAN(min_cluster_size=min, metric='euclidean', cluster_selection_method='eom') 
    return clusterer.fit_predict(embeddings) 

# fonction qui compte le nombre de texte par cluster tout en modifiant la dimension ainsi que la taille minimale des clusters 
def count_texts_per_cluster(embeddings):
    for i in range(6, 10):
        for j in range(3, 26):
            reduce_dimension(embeddings, i, method="umap")
            clusters = hdbscan_clustering(embeddings, j)
            

if __name__ == "__main__":
    filename = "../Corpus-texte/rap_nettoye.csv"
    text_column = "text"  
    df = load_data(filename, text_column)
    base_name = os.path.splitext(os.path.basename(filename))[0]
    embeddings_path = f"{base_name}_embeddings.npy" # selon le corpus le nom du fichier change
    taille_min = 15
    dim = 8
    print("Chargement des embeddings depuis le fichier...")
    embeddings = np.load(embeddings_path)



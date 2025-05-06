import warnings
warnings.simplefilter(action='ignore', category=FutureWarning)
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
    return df

filename = "../Data/Corpus_Textes/youtube_comments2.csv"
text_column = "text"  
embedding_model_str = "all-MiniLM-L6-v2"
df = load_data(filename, text_column)
base_name = os.path.splitext(os.path.basename(filename))[0]
embeddings_path = f"Embeddings/emb_BERT_{embedding_model_str}_{base_name}.npy" # selon le corpus le nom du fichier change
taille_min = 15
dim = 8
print("Chargement des embeddings depuis le fichier...")
embeddings = np.load(embeddings_path)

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

# fonction qui compte le nombre de texte par cluster tout en modifiant la dimension ainsi que la taille minimale des clusters à chaque itération
# et qui affiche le nombre de clusters et le nombre de textes par cluster
def count_texts_per_cluster(embeddings, df):
    for i in range(2, 10):  # dimensions
        for j in range(3, 26):  # min_cluster_size
            reduced = reduce_dimension(embeddings, i, method="pca")
            clusters = hdbscan_clustering(reduced, j)

            df_temp = df.copy()
            df_temp["cluster"] = clusters

            cluster_counts = df_temp["cluster"].value_counts().sort_index()
            n_total = len(cluster_counts)

            print(f"[dim={i}, min_size={j}] → clusters={n_total}")
            for cluster_id, count in cluster_counts.items():
                print(f"  cluster {cluster_id:<3} : {count} textes")
            print("-" * 40)

           

count_texts_per_cluster(embeddings, df)

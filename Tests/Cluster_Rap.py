import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import umap
import hdbscan
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer

# Charger les textes 
def load_data(filename):
    df = pd.read_csv(filename)
    ddf = df.dropna(subset=["text"])  # Supprime les lignes où "text" est NaN
    df["text"] = df["text"].astype(str)
    return df

#  Transformer les textes en embeddings BERT
def get_bert_embeddings(texts, model_name='all-MiniLM-L6-v2'):
    model = SentenceTransformer(model_name)
    embeddings = model.encode(texts, show_progress_bar=True)
    return embeddings

# Réduction de dimension avec UMAP 
def reduce_dimension(embeddings, n_components=2):
    umap_embeddings = umap.UMAP(n_components=n_components, metric='cosine').fit_transform(embeddings)
    return umap_embeddings

# Appliquer HDBSCAN
def apply_hdbscan(umap_embeddings, min_cluster_size=5):
    clusterer = hdbscan.HDBSCAN(min_cluster_size=min_cluster_size, metric='euclidean', cluster_selection_method='eom')
    labels = clusterer.fit_predict(umap_embeddings)
    return labels

# Afficher les résultats
def analyze_results(df, labels):
    df["cluster"] = labels
    num_clusters = len(set(labels)) - (1 if -1 in labels else 0)  # -1 = textes non classés
    print(f"Nombre de clusters trouvés : {num_clusters}")
    print(df["cluster"].value_counts())

    for cluster in range(num_clusters):
        print(f"\n🔹 Cluster {cluster} :")
        print(df[df["cluster"] == cluster]["text"].sample(3, random_state=42).tolist())

# Visualisation des clusters 


def plot_clusters_2D(umap_embeddings, labels):
    plt.figure(figsize=(10, 6))
    scatter = plt.scatter(umap_embeddings[:, 0], umap_embeddings[:, 1], c=labels, cmap="tab10", alpha=0.7)
    plt.colorbar(scatter)
    plt.title("Clusters des textes en 2D avec UMAP")
    plt.xlabel("Dimension 1")
    plt.ylabel("Dimension 2")
    plt.show()

# Exécuter tout le pipeline 
def main():
    filename = "/Users/theopalagi/Documents/Telecom/Artishow/llm-ssc/Corpus-texte/Rap.csv"  
    df = load_data(filename)
    texts = df["text"].tolist()

    print(" Génération des embeddings BERT...")
    embeddings = get_bert_embeddings(texts)

    print(" Réduction de dimension avec UMAP...")
    umap_embeddings = reduce_dimension(embeddings)

    print(" Application de HDBSCAN...")
    labels = apply_hdbscan(umap_embeddings)

    print(" Analyse des résultats...")
    analyze_results(df, labels)

    plot_clusters_2D(umap_embeddings, labels)

    print(" Affichage du graphique...")
    plot_clusters(umap_embeddings, labels)

if __name__ == "__main__":
    main()

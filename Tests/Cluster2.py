import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import umap
import hdbscan
from sentence_transformers import SentenceTransformer
from sklearn.feature_extraction.text import TfidfVectorizer
import plotly.express as px  

# Charger les textes 
def load_data(filename):
    df = pd.read_csv(filename)
    df["text"] = df["text"].astype(str).fillna("")
    return df

# Transformer les textes en embeddings BERT
def get_bert_embeddings(texts, model_name='paraphrase-MiniLM-L6-v2'):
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

# Extraire les mots-clés principaux avec TF-IDF
def extract_keywords(texts, top_n=1):
    vectorizer = TfidfVectorizer(stop_words='english', max_features=1000)
    X = vectorizer.fit_transform(texts)
    feature_array = np.array(vectorizer.get_feature_names_out())

    keywords = []
    for i in range(X.shape[0]):
        row = X[i].toarray().flatten()
        top_indices = row.argsort()[-top_n:]  # Indices des top mots-clés
        top_words = feature_array[top_indices]
        keywords.append(", ".join(top_words))  # Convertir en string
    return keywords

# Afficher les résultats avec les tags
def analyze_results(df, labels):
    df["cluster"] = labels
    num_clusters = len(set(labels)) - (1 if -1 in labels else 0)  # -1 = textes non classés
    print(f"Nombre de clusters trouvés : {num_clusters}")
    print(df["cluster"].value_counts())

    for cluster in range(num_clusters):
        print(f"\n🔹 Cluster {cluster} :")
        print(df[df["cluster"] == cluster][["text", "tag"]].sample(3, random_state=42))

# Visualisation des clusters en 2D avec Plotly
def plot_clusters_2D(df):
    fig = px.scatter(df, x="umap_x", y="umap_y", color="tag",
                     title="Visualisation des Clusters avec les Tags",
                     hover_data=["text"])
    fig.show()

# Exécuter tout le pipeline 
def main():
    filename = "/Users/theopalagi/Documents/Telecom/Artishow/llm-ssc/Corpus-texte/Rap.csv"  
    df = load_data(filename)

    # Générer les tags avec TF-IDF
    print(" Génération des tags TF-IDF...")
    df["tag"] = extract_keywords(df["text"]) 

    # Transformer les textes en embeddings BERT
    texts = df["text"].tolist()
    print(" Génération des embeddings BERT...")
    embeddings = get_bert_embeddings(texts)

    # Réduction de dimension avec UMAP
    print(" Réduction de dimension avec UMAP...")
    umap_embeddings = reduce_dimension(embeddings)

    # Appliquer HDBSCAN
    print(" Application de HDBSCAN...")
    labels = apply_hdbscan(umap_embeddings)

    # Ajouter les coordonnées UMAP au DataFrame
    df["umap_x"] = umap_embeddings[:, 0]
    df["umap_y"] = umap_embeddings[:, 1]
    df["cluster"] = labels

    # Analyser les résultats
    print(" Analyse des résultats...")
    analyze_results(df, labels)

    # Visualiser les clusters avec les tags
    print(" Affichage du graphique interactif avec Plotly...")
    plot_clusters_2D(df)

    # Sauvegarder le nouveau fichier avec tags et clusters
    #df.to_csv("Rap_tagged_clusters.csv", index=False)
    #print(" Fichier Rap_tagged_clusters.csv enregistré avec les clusters et les tags.")

if __name__ == "__main__":
    main()

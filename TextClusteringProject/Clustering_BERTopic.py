import pandas as pd
import re
import os
import numpy as np
import plotly.express as px
from nltk.corpus import stopwords
from nltk.tokenize import RegexpTokenizer
from bertopic import BERTopic
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
from sklearn.cluster import KMeans
import hdbscan

# Prétraitement global (conserve ton code existant)
tokenizer = RegexpTokenizer(r'\w+')
stop_words = set(stopwords.words('english'))
rhythmic_sounds = {
    "yeah", "yea", "bra", "braa", "wooh", "woo", "uh", "huh", "ayy", "yo",
    "skrr", "ooh", "hmmm", "hmm", "eh", "ouh", "woah", "ohh", "hey"
}
custom_stopwords = stop_words.union(rhythmic_sounds)

def pretrait_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text)
    tokens = tokenizer.tokenize(text)
    tokens = [word for word in tokens if word not in custom_stopwords and len(word) > 2]
    return ' '.join(tokens)


def pipeline_bertopic(
    csv_path,
    text_column="text",
    embedding_model_str="gtr-t5-large",
    clustering_method="kmeans",
    n_components_pca=9,
    n_clusters=3,
    min_cluster_size=15,
    show_plot=True
):
    # Chargement des données
    df = pd.read_csv(csv_path).dropna(subset=[text_column])
    df[text_column] = df[text_column].astype(str)
    df["clean_text"] = df[text_column].apply(pretrait_text)
    docs = df["clean_text"].tolist()
    embedding_file_path = f"Embeddings/emb_BERT_{embedding_model_str}.npy"

    # Embeddings
    os.makedirs("Embeddings", exist_ok=True)

    if os.path.exists(embedding_file_path):
        print(f" Chargement des embeddings depuis : {embedding_file_path}")
        embeddings = np.load(embedding_file_path) 
    else:
        print(f"  Calcul des embeddings avec : {embedding_model_str}")
        embeddings = embedding_model_str.encode(docs, show_progress_bar=True)
        np.save(embedding_file_path, embeddings)
        print(f" Embeddings sauvegardés dans : {embedding_file_path}")


    # Clustering model
    if clustering_method == "hdbscan":
        cluster_model = hdbscan.HDBSCAN(
            min_cluster_size=min_cluster_size,
            metric='euclidean',
            cluster_selection_method='eom',
            prediction_data=True
        )
    elif clustering_method == "kmeans":
        cluster_model = KMeans(n_clusters=n_clusters, random_state=42)
    else:
        raise ValueError("Méthode de clustering non reconnue. Utilise 'hdbscan' ou 'kmeans'.")

    # Modèle BERTopic
    topic_model = BERTopic(
        embedding_model=embedding_model_str,
        umap_model=PCA(n_components=n_components_pca),
        hdbscan_model=cluster_model,
        calculate_probabilities=True
    )

    topics, probs = topic_model.fit_transform(docs, embeddings=embeddings)

    # Analyse des topics
    topic_info = topic_model.get_topic_info()
    print("\n Résumé des topics :")
    print(topic_info.head())

    for topic_id in topic_info["Topic"].tolist():
        if topic_id == -1:
            continue
        print(f"\n🔹 Topic {topic_id} :")
        for word, _ in topic_model.get_topic(topic_id):
            print(f" - {word}")

    # Visualisation
    if show_plot:
        reducer_2d = PCA(n_components=2)
        embeddings_2d = reducer_2d.fit_transform(embeddings)

        df_visu = pd.DataFrame({
            "x": embeddings_2d[:, 0],
            "y": embeddings_2d[:, 1],
            "cluster": topics,
            "text": df[text_column]
        })

        fig = px.scatter(
            df_visu, x="x", y="y", color=df_visu["cluster"].astype(str),
            title=f"Visualisation des clusters ({clustering_method})",
            hover_data=["text"]
        )
        fig.show()

    return topic_model, topics, probs

if __name__ == "__main__":
    pipeline_bertopic(
        csv_path="../Data/Corpus_Textes/rap_nettoye.csv",
        embedding_model_str="gtr-t5-large",
        clustering_method="kmeans",
        n_clusters=3,
        n_components_pca=9
    )

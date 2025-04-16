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

os.makedirs("Modèle", exist_ok=True)
embedding_model_str = "gtr-t5-large"
clustering_method = "kmeans"   
n_components_pca = 9
n_clusters = 3                 # utile si clustering_method == "kmeans"
min_cluster_size = 15          # utile si clustering_method == "hdbscan"


embedding_model = SentenceTransformer(embedding_model_str)
if clustering_method == "kmeans":
    model_dir_name = os.path.join("Modèle",f"{embedding_model_str}_{clustering_method}_{n_clusters}_{n_components_pca}")
elif clustering_method == "hdbscan":
    model_dir_name = os.path.join("Modèle",f"{embedding_model_str}_{clustering_method}_{min_cluster_size}_{n_components_pca}")
embedding_file_path = f"Embeddings/emb_BERT_{embedding_model_str}.npy"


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



filename = "../Data/Corpus_Textes/rap_nettoye.csv"
df = pd.read_csv(filename).dropna(subset=["text"])
df["text"] = df["text"].astype(str)
df["clean_text"] = df["text"].apply(pretrait_text)
docs = df["clean_text"].tolist()


os.makedirs("Embeddings", exist_ok=True)

if os.path.exists(embedding_file_path):
    print(f" Chargement des embeddings depuis : {embedding_file_path}")
    embeddings = np.load(embedding_file_path)
else:
    print(f"  Calcul des embeddings avec : {embedding_model_str}")
    embeddings = embedding_model.encode(docs, show_progress_bar=True)
    np.save(embedding_file_path, embeddings)
    print(f" Embeddings sauvegardés dans : {embedding_file_path}")

# ici comme avec les embeddings si on a déjà entrainé le modèle une fois il ne sert a rien de le refaire car il est enregistré 
if os.path.exists(model_dir_name):
    print(f" Chargement du modèle BERTopic depuis : {model_dir_name}")
    topic_model = BERTopic.load(model_dir_name)
    topics, probs = topic_model.transform(docs, embeddings=embeddings)
    print(topics, probs)
else:
    print(f"  Entraînement d’un nouveau modèle BERTopic ({clustering_method})")
    
    if clustering_method == "hdbscan":
        cluster_model = hdbscan.HDBSCAN(min_cluster_size=min_cluster_size, metric='euclidean', cluster_selection_method='eom',  prediction_data=True)
    elif clustering_method == "kmeans":
        cluster_model = KMeans(n_clusters=n_clusters, random_state=42)
    else:
        raise ValueError("Méthode de clustering non reconnue : hdbscan ou kmeans attendu.")

    topic_model = BERTopic(
        embedding_model=embedding_model,
        umap_model=PCA(n_components=n_components_pca),
        hdbscan_model=cluster_model,
        calculate_probabilities=True,
    )

    topics, probs = topic_model.fit_transform(docs, embeddings=embeddings)
    print(topics, probs)
#on enregistre le model pour ne pas avoir besoin de refaire le calcul à chaque fois
    topic_model.save(
        model_dir_name,
        serialization="safetensors",
        save_ctfidf=True,
        save_embedding_model=embedding_model_str
    )
    print(f" Modèle BERTopic sauvegardé dans : {model_dir_name}")

# on trace comme sur la pipeline de base
reducer_2d = PCA(n_components=2)
embeddings_2d = reducer_2d.fit_transform(embeddings)

df_visu = pd.DataFrame({
    "x": embeddings_2d[:, 0],
    "y": embeddings_2d[:, 1],
    "cluster": topics,
    "text": df["text"]
})

fig = px.scatter(
    df_visu, x="x", y="y", color=df_visu["cluster"].astype(str),
    title=f"Visualisation des clusters ({clustering_method})",
    hover_data=["text"]
)
fig.show()

import pandas as pd
import numpy as np
import re
import nltk
import hdbscan
import umap
import matplotlib.pyplot as plt
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
from sklearn.feature_extraction.text import TfidfVectorizer
import plotly.express as px
nltk.download('punkt')
nltk.download('stopwords')
from nltk.tokenize import RegexpTokenizer
tokenizer = RegexpTokenizer(r'\w+')  # pour tokenizer les mots

# Nettoyage et prétraitement des textes
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text) #enlève les caractères spéciaux
    tokens = tokenizer.tokenize(text) # tokenize les mots
    stop_words = set(stopwords.words('english')) # enlève les stopwords
    tokens = [word for word in tokens if word not in stop_words and len(word) > 2]
    return ' '.join(tokens)

# Chargement des données avec choix de la colonne de texte
def load_data(filename, text_column="text"):
    df = pd.read_csv(filename) # charger le fichier CSV
    if text_column not in df.columns: # vérifier si la colonne existe
        raise ValueError(f"Colonne '{text_column}' introuvable dans les colonnes suivantes : {list(df.columns)}") 
    df = df.dropna(subset=[text_column]) # supprimer les lignes où la colonne texte est NaN
    df[text_column] = df[text_column].astype(str) # convertir la colonne en str
    df["text"] = df[text_column]  # normalisation du nom de colonne
    df["clean_text"] = df["text"].apply(preprocess_text) # nettoyage des textes
    return df

# Embeddings BERT
def get_bert_embeddings(texts, model_name='all-MiniLM-L6-v2'):  
    model = SentenceTransformer(model_name) 
    embeddings = model.encode(texts, show_progress_bar=True) 
    return embeddings

# Réduction de dimension

def reduce_dimension(embeddings, method="pca"):
    if method == "pca":
        pca = PCA(n_components=2) # réduction de dimension avec PCA
        return pca.fit_transform(embeddings) 
    elif method == "umap":
        return umap.UMAP(n_components=2, metric='cosine').fit_transform(embeddings)

# Clustering avec HDBSCAN
def apply_hdbscan(embeddings, min_cluster_size=5):
    clusterer = hdbscan.HDBSCAN(min_cluster_size=min_cluster_size, metric='euclidean', cluster_selection_method='eom') 
    return clusterer.fit_predict(embeddings) 

# Extraction de mots-clés dominants par cluster
def extract_cluster_keywords(df, n_keywords=10):
    cluster_keywords = {}
    for cluster in sorted(df['cluster'].unique()): 
        if cluster == -1: # ignorer les valeurs -1
            continue
        texts = df[df['cluster'] == cluster]['clean_text'] # extraire les textes du cluster
        vectorizer = TfidfVectorizer(max_features=1000, stop_words='english') # vectorisation des textes
        X = vectorizer.fit_transform(texts) 
        scores = np.asarray(X.mean(axis=0)).flatten() # moyenne des scores TF-IDF
        top_indices = scores.argsort()[-n_keywords:][::-1] # indices des top mots-clés
        keywords = [vectorizer.get_feature_names_out()[i] for i in top_indices] 
        cluster_keywords[cluster] = keywords # stocker les mots-clés
    return cluster_keywords

# Analyse des résultats
def analyze_results(df, labels):
    df["cluster"] = labels # assigner les labels aux clusters
    num_clusters = len(set(labels)) - (1 if -1 in labels else 0) # nombre de clusters
    print(f"Nombre de clusters trouvés : {num_clusters}") # afficher le nombre de clusters
    print(df["cluster"].value_counts()) # afficher le nombre de textes par cluster

    for cluster in range(num_clusters):
        print(f"\n🔹 Cluster {cluster} :") 
        cluster_texts = df[df["cluster"] == cluster][["text"]] 
        n = min(3, len(cluster_texts))
        if n > 0:
            print(cluster_texts.sample(n, random_state=42))
        else:
            print("aucun texte dans ce cluster")


# Visualisation Plotly

def plot_clusters(df):
    fig = px.scatter(df, x="x", y="y", color=df["cluster"].astype(str), 
                     title="Visualisation des Clusters via PCA", 
                     hover_data=["text"])
    fig.show()

# Pipeline principal
def main():
    filename = "../Corpus-texte/Rap.csv"
    text_column = "text"  # à modifier si le nom de la colonne change (ex: 'lyrics')
    df = load_data(filename, text_column)

    print("Génération des embeddings BERT...")
    embeddings = get_bert_embeddings(df["clean_text"].tolist())

    print("Réduction de dimension...")
    reduced = reduce_dimension(embeddings, method="pca")
    df["x"], df["y"] = reduced[:, 0], reduced[:, 1]

    print("Application de HDBSCAN...")
    df["cluster"] = apply_hdbscan(reduced)

    print("Analyse des résultats...")
    analyze_results(df, df["cluster"])

    print("Visualisation des clusters...")
    plot_clusters(df)

    print("Mots-clés dominants par cluster :")
    keywords = extract_cluster_keywords(df)
    for cluster, words in keywords.items():
        print(f"Cluster {cluster} : {', '.join(words)}")

if __name__ == "__main__":
    main()
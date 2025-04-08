import pandas as pd
import numpy as np
import re # pour le netooyage de texte 
import nltk
import hdbscan
import umap.umap_ as umap
#import matplotlib.pyplot as plt
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from sentence_transformers import SentenceTransformer
from sklearn.decomposition import PCA
from sklearn.feature_extraction.text import TfidfVectorizer
import plotly.express as px
#nltk.download('punkt')
#nltk.download('stopwords')
from nltk.tokenize import RegexpTokenizer
tokenizer = RegexpTokenizer(r'\w+')  # pour tokenizer les mots
import os # pour vérifier si le fichier existe lorsque je vais charger mes embeddings
from sklearn.cluster import KMeans


# Nettoyage et prétraitement des textes
def pretrait_text(text):
    text = text.lower() # convertir en minuscules
    text = re.sub(r'[^a-z\s]', '', text) #enlève les caractères spéciaux
    tokens = tokenizer.tokenize(text) # tokenize les mots
    stop_words = set(stopwords.words('english')) # enlève les stopwords
    rhythmic_sounds = {
    "yeah", "yea", "bra", "braa", "wooh", "woo", "uh", "huh", "ayy", "yo", "skrr", "ooh", "hmmm", "hmm", "eh", "ouh", "woah", "ohh", "hey" }
    custom_stopwords = stop_words.union(rhythmic_sounds) # enlève les sons rythmiques
    tokens = [word for word in tokens if word not in custom_stopwords and len(word) > 2]
    return ' '.join(tokens)

# Chargement des données avec choix de la colonne de texte
def load_data(filename, text_column="text"):
    df = pd.read_csv(filename) # charger le fichier CSV
    if text_column not in df.columns: # vérifier si la colonne existe
        raise ValueError(f"Colonne '{text_column}' introuvable dans les colonnes suivantes : {list(df.columns)}") 
    df = df.dropna(subset=[text_column]) # supprimer les lignes où la colonne texte est NaN
    df[text_column] = df[text_column].astype(str) # convertir la colonne en str
    df["text"] = df[text_column]  # normalisation du nom de colonne
    df["clean_text"] = df["text"].apply(pretrait_text) # nettoyage des textes
    return df

# Embeddings BERT
def embeddings_text(texts, model_name='gtr-t5-large'):  
    model = SentenceTransformer(model_name) 
    embeddings = model.encode(texts, show_progress_bar=True) 
    return embeddings

# Réduction de dimension

def reduce_dimension(embeddings, n, method="pca"):
    if method == "pca":
        pca = PCA(n) # réduction de dimension avec PCA
        return pca.fit_transform(embeddings) 
    elif method == "umap":
        return umap.UMAP(n, metric='cosine').fit_transform(embeddings)
    
def reduce_dimension_3D(embeddings, method="pca"):
    if method == "pca":
        pca = PCA(n_components=3) # réduction de dimension avec PCA
        return pca.fit_transform(embeddings) 
    elif method == "umap":
        return umap.UMAP(n_components=3, metric='cosine').fit_transform(embeddings)

# Clustering avec HDBSCAN ou KMeans
def clustering(embeddings, min, n_cluster, method="hdbscan"):
    if method == "hdbscan":
        clusterer = hdbscan.HDBSCAN(min_cluster_size=min, metric='euclidean', cluster_selection_method='eom') 
        return clusterer.fit_predict(embeddings) 
    elif method == "KMeans":
        clusterer = KMeans(n_clusters = n_cluster, random_state=42 )
        return clusterer.fit_predict(embeddings)

# Extraction de mots-clés dominants par cluster
def cluster_keywords(df, n_keywords=10):
    cluster_keywords = {}
    for cluster in sorted(df['cluster'].unique()): 
        if cluster == -1: # ignorer les valeurs -1
            continue
        texts = df[df['cluster'] == cluster]['clean_text'] # extraire les textes du cluster
        vectorizer = TfidfVectorizer(max_features=1000) # vectorisation des textes
        X = vectorizer.fit_transform(texts) # transformer les textes en vecteurs TF-IDF
        scores = np.asarray(X.mean(axis=0)).flatten() # moyenne des scores TF-IDF
        top_indices = scores.argsort()[-n_keywords:][::-1] # indices des top mots-clés
        keywords = [vectorizer.get_feature_names_out()[i] for i in top_indices] 
        cluster_keywords[cluster] = keywords # stocker les mots-clés
    return cluster_keywords

# Analyse des résultats
def analyse_result(df, labels):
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
def affichage_clusters(df, dim, taille_min):
    titre = f"Visualisation 2D (PCA) — Clustering sur {dim}D, min_cluster_size = {taille_min}" # pour pouvoir mieux comparer et s'y retrouver
    fig = px.scatter(
        df,
        x="x",
        y="y",
        color=df["cluster"].astype(str),
        title=titre,
        hover_data=["text"]
    )
    fig.show()

def affichage_clusters_3d(df):
    fig = px.scatter_3d(
        df,x="x",y="y",z="z",color=df["cluster"].astype(str),
        title="Visualisation 3D des clusters",
        hover_data=["text"])
    fig.show()


def affichage_clusters_sans_bruit(df):
    filtered_df = df[df["cluster"] != -1]  # on enlève le cluster -1 qui est le bruit selon HDBSCAN

    fig = px.scatter(
        filtered_df,
        x="x",
        y="y",
        color=filtered_df["cluster"].astype(str),
        title="Visualisation des Clusters (HDBSCAN sans bruit)",
        hover_data=["text"]
    )
    fig.show()

# Affiche 3 lignes du dataframe pour chaque cluster
def afficher_exemples_clusters(df, max_length=150, include_noise=True):
    clusters = sorted(df["cluster"].unique())
    print("\nExemples de textes courts par cluster :")
    print("-" * 60)

    for cluster in clusters:
        if not include_noise and cluster == -1:
            continue
        subset = df[df["cluster"] == cluster]
        subset = subset[subset["text"].str.len() <= max_length]

        if not subset.empty:
            exemple = subset.sample(1, random_state=42).iloc[0]
            print(f"Cluster {cluster}")
            print(f"Texte original : {exemple['text']}")
            print(f"Texte nettoyé  : {exemple['clean_text']}")
            print(f"Coordonnées   : x = {exemple['x']:.2f}, y = {exemple['y']:.2f}")
            print("-" * 60)
        else:
            print(f"Cluster {cluster} : Aucun texte court disponible.")


# Pipeline principal
def main():
    filename = "../Data/Corpus_Textes/rap_nettoye.csv" # choisir le fichier CSV à charger 
    text_column = "text"  
    df = load_data(filename, text_column)
    modèle = 'gtr-t5-large' # modèle BERT à utiliser
    méthode = "KMeans"
    n_cluster = 3
    embeddings_dir = "Embeddings"
    embeddings_path = os.path.join(embeddings_dir, f"embeddings_{modèle}.npy")

    taille_min = 20 # à choisir (taille miniale d'un cluster)
    dim = 9 # à choisir (dimension des embeddings avant clustering)

    if os.path.exists(embeddings_path):
        print(f"Chargement des embeddings depuis {embeddings_path}...")
        embeddings = np.load(embeddings_path)
    else:
        print(f" Calcul des embeddings BERT avec {modèle}...")
        embeddings = embeddings_text(df["text"].tolist(), model_name=modèle)
        np.save(embeddings_path, embeddings)
        print(f" Embeddings sauvegardés dans {embeddings_path}.")


    print("Réduction de dimension...")
    reduced_1 = reduce_dimension(embeddings,dim , method="pca") 
    

    print("Application de HDBSCAN...")
    df["cluster"] = clustering(reduced_1, taille_min, n_cluster, méthode) 

    print("Analyse des résultats...")
    analyse_result(df, df["cluster"])


    print("Visualisation des clusters...")
    reduced_2 = reduce_dimension(embeddings, 2, method="pca")
    df["x"], df["y"] = reduced_2[:, 0], reduced_2[:, 1]
    affichage_clusters(df, dim, taille_min)
    

    #restard 3d
    reduced_3 = reduce_dimension_3D(embeddings)
    df["x"], df["y"], df["z"] = reduced_3[:, 0], reduced_3[:, 1], reduced_3[:, 2]
    affichage_clusters_3d(df)

    print("Mots-clés dominants par cluster :")
    keywords = cluster_keywords(df)
    for cluster, words in keywords.items():
        print(f"Cluster {cluster} : {', '.join(words)}")
    afficher_exemples_clusters(df)


if __name__ == "__main__":
    main()
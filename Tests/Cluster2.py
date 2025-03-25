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
tokenizer = RegexpTokenizer(r'\w+') 

# Nettoyage et prétraitement des textes
def preprocess_text(text):
    text = text.lower()
    text = re.sub(r'[^a-z\s]', '', text) #enlève les caractères spéciaux 
    tokens = tokenizer.tokenize(text) # tokenize les mots
    stop_words = set(stopwords.words('english')) # enlève les stopwords
    tokens = [word for word in tokens if word not in stop_words and len(word) > 2]
    return ' '.join(tokens)

# Charger les textes 
def load_data(filename):
    df = pd.read_csv(filename)
    df = df.dropna(subset=["text"])  # Supprime les lignes où "text" est NaN
    df["text"] = df["text"].astype(str)
    return df

# Transformer les textes en embeddings BERT
def get_bert_embeddings(texts, model_name='all-MiniLM-L6-v2'):
    model = SentenceTransformer(model_name)
    embeddings = model.encode(texts, show_progress_bar=True)
    return embeddings


# Réduction de dimension avec UMAP 
def reduce_dimension(embeddings, n_components=2):
    umap_embeddings = umap.UMAP(n_components=n_components, metric='cosine').fit_transform(embeddings)
    return umap_embeddings

# Réduction de dimension avec ACP
def reduce_dimension_pca(embeddings, n_components=2):
    pca = PCA(n_components=n_components)
    pca_embeddings = pca.fit_transform(embeddings)
    return pca_embeddings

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

# Regrouper les tags en grandes catégories
def group_tags(tag):
    # Dictionnaire des grandes catégories pour classer les mots-clés
    themes = {
        "argent": ["money", "cash", "rich", "gold", "purple", "dollar", "bank", "career", "guap", "paper", "cheddar", "bands"],
        "violence": ["gun", "fight", "war", "kill", "fuck",  ],
        "amour": ["love", "heart", "kiss", "girl", "bitch"],
        "rue": ["street", "hood", "ghetto"],
        "drogue": ["weed", "cocaine", "smoke", "drug"],
        "ego": ["king", "boss", "power", "respect", "niggas", "nigga"],
    }

    for theme, words in themes.items():
        if tag in words:
            return theme
    return "autre"  # Pour les mots qui ne sont pas dans une catégorie

# Affiner le tag en fonction de la description "completion"
def categorize_from_completion(row):
    completion_text = row["completion"].lower()
    raw_tag = row["raw_tag"]  # le mot-clé extrait des paroles de rap
    if any(word in completion_text for word in ["money", "rich", "millionaire", "bank", "career", "wealth"]):
        return "argent"
    elif any(word in completion_text for word in ["violence", "gun", "fight", "shoot", "prison", "crime", "murder"]):
        return "violence"
    elif any(word in completion_text for word in ["love", "romance", "relationship", "woman", "passion", "girlfriend"]):
        return "amour"
    elif any(word in completion_text for word in ["street", "gang", "gangster", "ghetto", "neighborhood", "hustle"]):
        return "rue"
    elif any(word in completion_text for word in ["drug", "cocaine", "weed", "smoke", "joint", "dealer"]):
        return "drogue"
    elif any(word in completion_text for word in ["ego", "power", "respect", "king", "success", "boss", "fame"]):
        return "ego"
    else:
        return raw_tag  # Si aucun thème détecté, on garde le mot-clé brut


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
    df["raw_tag"] = extract_keywords(df["text"]) # Génère des mots-clés basés sur le texte de rap

    # Regrouper les tags en catégories
    df["raw_tag"] = df["raw_tag"].apply(group_tags)

    # Affiner les tags en utilisant la colonne "completion"
    df["tag"] = df.apply(categorize_from_completion, axis=1)

    # Vérification rapide des tags générés
    print(df[["text", "completion", "raw_tag", "tag"]].head(10))  # Afficher les 10 premiers tags

    # Transformer les textes en embeddings BERT
    texts = df["text"].tolist()
    print(" Génération des embeddings BERT...")
    embeddings = get_bert_embeddings(texts)

    # Vérification
    print(f"Shape des embeddings : {embeddings.shape}")  # Vérifie que la taille est correcte

    # Réduction de dimension (choisir UMAP ou PCA)
    use_pca = True  # Changer en False si UMAP

    if use_pca:
        print(" Réduction de dimension avec ACP...")
        reduced_embeddings = reduce_dimension_pca(embeddings, n_components=2)
    else:
        print(" Réduction de dimension avec UMAP...")
        reduced_embeddings = reduce_dimension(embeddings)
    
    # Appliquer HDBSCAN
    print(" Application de HDBSCAN...")
    labels = apply_hdbscan(reduced_embeddings)

    # Ajouter les coordonnées UMAP au DataFrame
    df["dim_x"] = reduced_embeddings[:, 0]
    df["dim_y"] = reduced_embeddings[:, 1]
    df["cluster"] = labels

    # Analyser les résultats
    print(" Analyse des résultats...")
    analyze_results(df, labels)

    # Visualiser les clusters avec les tags
    print(" Affichage du graphique interactif avec Plotly...")
    fig = px.scatter(df, x="dim_x", y="dim_y", color="tag",
                    title="Visualisation des Clusters avec ACP ou UMAP",
                    hover_data=["text"])
    fig.show()

    # Sauvegarder le nouveau fichier avec tags et clusters
    #df.to_csv("Rap_tagged_clusters.csv", index=False)
    #print(" Fichier Rap_tagged_clusters.csv enregistré avec les clusters et les tags.")

if __name__ == "__main__":
    main()

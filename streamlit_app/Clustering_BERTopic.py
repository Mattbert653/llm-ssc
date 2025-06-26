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
import umap
from sklearn.feature_extraction.text import CountVectorizer
from bertopic.vectorizers import ClassTfidfTransformer
#import nltk
#nltk.download('stopwords')  # à exécuter une seule fois
# Assurez-vous d'avoir les bibliothèques nécessaires installées :


import nltk

# 👇 Ajout automatique du chemin et téléchargement si besoin
nltk.data.path.append('/home/onyxia/nltk_data')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords', download_dir='/home/onyxia/nltk_data')


# Prétraitement global 
tokenizer = RegexpTokenizer(r'\w+')

# Stopwords anglais + français
stop_words_en = set(stopwords.words('english'))
stop_words_fr = set(stopwords.words('french'))
stop_words = stop_words_en.union(stop_words_fr)

# Sons rythmiques et mots vides contextuels
rhythmic_sounds = {
    "yeah", "yea", "bra", "braa", "wooh", "woo", "uh", "huh", "ayy", "yo",
    "skrr", "ooh", "hmmm", "hmm", "eh", "ouh", "woah", "ohh", "hey", "get", "got", "let's", "come on", "c'mon",
    "let's go", "go", "come", "come on", "let's do it", "do it", "do ya", "do you", "do you wanna",
    "do you want", "do you wanna go", "do you want to", "let's get", "let's go", "let's do", "let's have",
    "let's make", "let's see", "let's take", "let's try", "let's work", "let's play", "let's sing","one", "two", "three", 
    "four", "five", "six", "seven", "eight", "nine", "ten", "cause", "because", "so", "and", "but", "or", "if", "then",
    "when", "while", "where", "why", "how", "what", "who", "which", "that", "this", "these", "those",
    "there", "here", "now", "later", "soon", "today", "tomorrow", "yesterday", "always", "never", "sometimes", "let", "like", "know", "want", "need", "think", "feel", "say", "tell", "see", "hear", "look", "watch", "read", "write",
    "speak", "talk", "listen", "play", "work", "make", "do", "go", "come", "get", "give", "take", "bring",
    "show", "find", "keep", "leave", "start", "stop", "try", "use", "call", "ask", "answer",
}
mots_vides = {
    "cette", "ainsi", "donc", "alors", "mais", "car", "parce", "pourquoi", "comment",
    "qui", "quoi", "où", "quand", "que", "dont", "si", "lorsque", "tandis",
    "bien que", "même si", "entre", "avec", "sans", "sous", "sur", "dans", "au", "à",
    "plus", "moins", "trop", "assez", "tellement", "vraiment", "peut-être", "leurs", "leur", "deux", "comme",
    "tout", "tous", "toute", "toutes", "quelques", "plusieurs", "certains", "certaines",
}
custom_stopwords = stop_words.union(rhythmic_sounds).union(mots_vides)

def pretrait_text(text):
    text = text.replace("’", "'")  # Normalise les apostrophes
    text = text.lower()
    text = re.sub(r"[^a-zàâçéèêëîïôûùüÿñæœ\s']", ' ', text)  # Garde lettres FR et apostrophes
    tokens = tokenizer.tokenize(text)
    tokens = [word for word in tokens if word not in custom_stopwords and len(word) > 2]
    return ' '.join(tokens)

def formuler_theme(keywords):
    mots = [word for word, _ in keywords]
    if not mots:
        return "Aucun thème identifiable"

    # Insérer un retour à la ligne tous les 5 mots
    lignes = [" ".join(mots[i:i+5]) for i in range(0, len(mots), 5)]
    return "Thème :<br>" + "<br>".join(lignes).capitalize()


def pipeline_bertopic(
    csv_path,
    save, 
    text_column,
    embedding_model_str,
    clustering_method,
    n_components_pca,
    n_clusters,
    min_cluster_size,
    show_plot, 
    langue, 
    reudction_dim
):
    fig = None

    # Chargement des données
    df = pd.read_csv(csv_path).dropna(subset=[text_column])
    df[text_column] = df[text_column].astype(str)
    df["clean_text"] = df[text_column].apply(pretrait_text)
    docs_clean = df["clean_text"].tolist()  
    docs = df[text_column].tolist()
    base_name = os.path.splitext(os.path.basename(csv_path))[0]
    embedding_file_path = f"Embeddings/emb_BERT_{embedding_model_str}_{base_name}.npy"

    # Embeddings
    os.makedirs("Embeddings", exist_ok=True)
    embedding_model = SentenceTransformer(embedding_model_str)

    if os.path.exists(embedding_file_path):
        print(f" Chargement des embeddings depuis : {embedding_file_path}")
        embeddings = np.load(embedding_file_path)
    else:
        print(f"  Calcul des embeddings avec : {embedding_model_str}")
        embeddings = embedding_model.encode(docs, show_progress_bar=True)
        np.save(embedding_file_path, embeddings)
        print(f" Embeddings sauvegardés dans : {embedding_file_path}")
    # Réduction de dimension
    if reudction_dim == "umap":
        red_model = umap.UMAP(
        n_neighbors=15,
        n_components=n_components_pca,
        metric='euclidean',
        random_state=42)

    elif reudction_dim == "pca":
        red_model = PCA(n_components=n_components_pca)
    
    else:
        raise ValueError("Méthode de réduction de dimension non reconnue. Utilise 'umap' ou 'pca'.")
    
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
    stop_words_list = stopwords.words(langue)
    vectorizer_model = CountVectorizer(stop_words=stop_words_list, ngram_range=(1, 5))
    ctfidf_model = ClassTfidfTransformer(
    reduce_frequent_words=True,
    bm25_weighting=True,
    ) # Réduit l'impact des mots trop fréquents
    topic_model = BERTopic(
        embedding_model=embedding_model,
        umap_model= red_model, #ou umap_model
        hdbscan_model=cluster_model,
        vectorizer_model=vectorizer_model,
        ctfidf_model=ctfidf_model,
        calculate_probabilities=True
    )

    topics, probs = topic_model.fit_transform(docs_clean, embeddings=embeddings)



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
        if reudction_dim == "umap":
            reducer_2d = umap.UMAP(
                            n_neighbors=15,
                            n_components=2,
                            metric='euclidean',
                            random_state=42)
        else: 
            reducer_2d = PCA(n_components=2)
        embeddings_2d = reducer_2d.fit_transform(embeddings)

        
        df_visu = pd.DataFrame({
            "x": embeddings_2d[:, 0],
            "y": embeddings_2d[:, 1],
            "cluster_id": topics,
            "Clusters": [formuler_theme(topic_model.get_topic(t)) if t != -1 else "Aucun thème" for t in topics],
            "text": df[text_column]
        })

        df_visu = df_visu[df_visu["cluster_id"] != -1]
        
        fig = px.scatter(
            df_visu,
            x="x",
            y="y",
            color="Clusters",
            title=f"Visualisation des clusters ({clustering_method})",
            hover_data=["text"],
            color_discrete_sequence=px.colors.qualitative.Set1  # ✅ Palette vive et variée
        )



    # enregistrement du nouveau corpus 
    if save == True:
        df["topic"] = topics
        output_dir = "Clusters_CSV"
        os.makedirs(output_dir, exist_ok=True)

        corpus_name = os.path.splitext(os.path.basename(csv_path))[0]

        for topic_id in sorted(set(topics)):
            cluster_df = df[df["topic"] == topic_id].copy()
            nb_docs = len(cluster_df)

            if topic_id != -1:
                keywords = topic_model.get_topic(topic_id)
                top_keywords = ", ".join([word for word, _ in keywords])
            else:
                top_keywords = "No topic"

            cluster_df["top_keywords"] = top_keywords
            cluster_df["theme"] = formuler_theme(keywords) #ajoute le thème formulé au .csv


            filename = f"{output_dir}/{corpus_name}_{topic_id}_{clustering_method}_docs.csv"
            if not os.path.exists(filename):
                cluster_df.to_csv(filename, index=False)
                print(f"📁 Fichier créé : {filename}")
            else:
                print(f"  Fichier déjà existant, non enregistré : {filename}")



    return topic_model, topics, probs, fig if show_plot else None

if __name__ == "__main__":
    pipeline_bertopic(
        csv_path="../Data/Corpus_Textes/rap_nettoye.csv",
        embedding_model_str="all-MiniLM-L6-v2",
        clustering_method="kmeans",
        n_clusters=2,
        min_cluster_size=20,
        text_column="text",
        show_plot=True,
        save=True,
        n_components_pca=5, 
        langue='english'  # Utilisez 'french' pour le français, 'english' pour l'anglais, etc.
    )

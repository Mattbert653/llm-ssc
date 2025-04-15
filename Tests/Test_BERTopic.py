from sklearn.datasets import fetch_20newsgroups
from bertopic import BERTopic
from umap import UMAP
from sklearn.feature_extraction.text import TfidfVectorizer
import spacy


# Télécharge le jeu de données :
data = fetch_20newsgroups(subset='all', remove=('headers', 'footers', 'quotes'))
documents = data.data[:1000]  # Choisis un sous-ensemble ou tout le jeu de données

# Charger le modèle de langue de spacy pour la lemmatisation :
nlp = spacy.load("en_core_web_sm")

def lemmatize(text):
    doc = nlp(text)
    return " ".join([token.lemma_ for token in doc if not token.is_stop and not token.is_punct])
# Appliquer la lemmatisation aux documents
documents_cleaned = [lemmatize(doc) for doc in documents]


# Vectorisation avec TF-IDF, en supprimant les stopwords anglais
vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(documents)

# Convertir la matrice creuse en matrice dense
X_dense = X.toarray()

# Crée un modèle UMAP avec des paramètres ajustés
umap_model = UMAP(n_components=1, n_neighbors=2, min_dist=0.1, metric='cosine')

# Crée un modèle BERTopic avec l'UMAP ajusté (sans n_topics)
topic_model = BERTopic(umap_model=umap_model)

# Entraîne le modèle sur les documents
topics, probabilities = topic_model.fit_transform(documents)

# Affiche les informations sur les topics générés
print(topic_model.get_topic_info())

# Visualise les topics
topic_model.visualize_topics()
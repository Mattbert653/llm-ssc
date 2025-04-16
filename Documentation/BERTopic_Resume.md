
# 🧠 BERTopic : Modélisation de Thèmes avec Transformers

BERTopic est une méthode de modélisation de thèmes qui combine des modèles de langage pré-entraînés (comme BERT) avec des techniques de réduction de dimensionnalité et de clustering pour identifier des sujets cohérents dans un corpus de documents.

## 📊 Schéma du Pipeline BERTopic

![Schéma BERTopic](https://maartengr.github.io/BERTopic/_images/algorithm_overview.png)

*Source : [BERTopic Documentation](https://maartengr.github.io/BERTopic/algorithm/algorithm.html)*

## 🔁 Étapes du Pipeline

1. **Embedding des documents**  
   Utilisation de modèles comme `all-MiniLM-L6-v2` pour transformer les documents en vecteurs numériques capturant leur sémantique.

2. **Réduction de dimensionnalité (UMAP)**  
   Application de UMAP pour projeter les embeddings dans un espace de dimension inférieure tout en préservant la structure des données.

3. **Clustering (HDBSCAN)**  
   Regroupement des documents en clusters thématiques à l'aide de HDBSCAN, qui identifie des groupes de densité variable sans imposer de forme spécifique.

4. **Vectorisation (Bag-of-Words)**  
   Conversion des textes en représentations bag-of-words pour chaque cluster, facilitant l'analyse des mots fréquents par thème.

5. **Pondération (c-TF-IDF)**  
   Calcul du c-TF-IDF (class-based TF-IDF) pour identifier les mots caractéristiques de chaque cluster, en comparant leur fréquence dans un cluster par rapport à l'ensemble des clusters.

6. **Affinage des représentations (optionnel)**  
   Utilisation de modèles supplémentaires comme KeyBERT, GPT ou T5 pour affiner les représentations des thèmes et améliorer leur interprétabilité.

## 🧪 Exemple de Code

```python
from bertopic import BERTopic
from sentence_transformers import SentenceTransformer
from umap import UMAP
from hdbscan import HDBSCAN
from sklearn.feature_extraction.text import CountVectorizer
from bertopic.vectorizers import ClassTfidfTransformer
from bertopic.representation import KeyBERTInspired

# Étape 1 - Embedding
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Étape 2 - Réduction de dimensionnalité
umap_model = UMAP(n_neighbors=15, n_components=5, min_dist=0.0, metric='cosine')

# Étape 3 - Clustering
hdbscan_model = HDBSCAN(min_cluster_size=15, metric='euclidean', cluster_selection_method='eom', prediction_data=True)

# Étape 4 - Vectorisation
vectorizer_model = CountVectorizer(stop_words="english")

# Étape 5 - Pondération
ctfidf_model = ClassTfidfTransformer()

# Étape 6 - Affinage (optionnel)
representation_model = KeyBERTInspired()

# Assemblage du modèle BERTopic
topic_model = BERTopic(
    embedding_model=embedding_model,
    umap_model=umap_model,
    hdbscan_model=hdbscan_model,
    vectorizer_model=vectorizer_model,
    ctfidf_model=ctfidf_model,
    representation_model=representation_model
)
```

## 📚 Ressources Supplémentaires

- [Documentation Officielle BERTopic](https://maartengr.github.io/BERTopic/)
- [Article sur BERTopic](https://arxiv.org/abs/2203.05794)
- [Exemples de Visualisations](https://maartengr.github.io/BERTopic/getting_started/visualization/visualization.html)

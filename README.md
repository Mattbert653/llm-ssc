# 🧠 Analyse de Thèmes dans des Corpus Textuels en NLP (LLM-SSC)

## 🎯 Objectif

Ce projet vise à **extraire automatiquement des thématiques** (ou _topics_) à partir d’un corpus de textes (comme des commentaires YouTube ou des paroles de rap) en utilisant des techniques de **traitement du langage naturel (NLP)** et **d’apprentissage non supervisé**.

L’objectif est de répondre à la question suivante :  
**Quels sont les grands sujets abordés dans un corpus sans connaître à l’avance les catégories ?**
Pour cela on a développé une application web facile d'accès et d'utilisation (en open source) permettant aux chercheurs en sciens sociales de s'en servir de manière intuitive.

---

## 🔍 Pourquoi utiliser BERTopic ?

`BERTopic` permet de :

- transformer les textes en **vecteurs sémantiques** avec BERT
- **regrouper** automatiquement les textes similaires par thème
- **extraire les mots-clés** de chaque thème grâce à une pondération c-TF-IDF
- **visualiser** les résultats (graphiquement et dans des fichiers CSV)

---

## 🧪 Méthodologie

1. **Prétraitement** des textes (nettoyage, stopwords, mots parasites)
2. **Vectorisation** des textes avec `SentenceTransformer` (`all-MiniLM-L6-v2`)
3. **Réduction de dimensionnalité** avec PCA
4. **Clustering non supervisé** avec KMeans
5. **Extraction de thèmes** via BERTopic et c-TF-IDF
6. **Export** des résultats en CSV + visualisation interactive avec Plotly

Pour voir l'implémentation de la pipeline final : [Clustering_BERTopic](./TextClusteringProject/Clustering_BERTopic.py).  
Pour comprendre mieux son implémentation, vous pouvez regardez le notebook prévu à cet effet : [Notebook_clustering](./TextClusteringProject/NoteBook_Clustering.ipynb).

---

## 🛠️ Lancer le projet

### 1. Allez sur notre app web

L'utilisation devrait être claire et instinctive ! (sinon c'est que nous n'avons pas bien réalisé ce que l'on voulait 😉)

---

### Lancer le projet en local

Si vous préférez le lancer en local voici les étapes à suivre.

# 1. Installer les dépendances

Créez d'abord, si vous le souhaitez un environnement :

```bash
    python3 -m venv .venv
```

Ensuite installe les dépendances
Sur maxOS/Linux : à la racine du projet

```bash
    source .venv/bin/activate
```

    Sur Windows :

```bash
    .venv\Scripts\Activate.ps1
```

Installez les dépendances dans votre environnement :

```bash
pip install pandas numpy plotly nltk bertopic sentence-transformers scikit-learn hdbscan umap-learn streamlit
```

# 2. Enregistrez le dossier `streamlit_app` sur votre PC

Enregistrez le dans le dossier de votre projet.

# 3. ~ VotreProjet/streamlit_app

Taper la commande suivant pour lancer l'app et utilisez la :

```bash
    streamlit run streamlit_app.py
```

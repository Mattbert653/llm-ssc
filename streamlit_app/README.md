# 🔍 Application Streamlit - Clustering de textes avec BERTopic

Cette application permet de charger un fichier `.csv`, d'appliquer un clustering thématique avec **BERTopic**, et de visualiser les résultats en 2D grâce à **Plotly**. Elle repose sur l'utilisation d'embeddings BERT et de méthodes de clustering (`kmeans` ou `hdbscan`).

---

## 📦 Bibliothèques nécessaires

Assurez-vous d'avoir installé les bibliothèques suivantes (listées aussi dans `requirements.txt`) :

```bash
pip install pandas numpy plotly nltk bertopic sentence-transformers scikit-learn hdbscan umap-learn streamlit
```

⚠️ Il faudra également **télécharger les stopwords de NLTK** une seule fois :

```python
import nltk
nltk.download('stopwords')
```

---

## 🚀 Lancer l'application

Dans le terminal, placez-vous dans le dossier du projet contenant `streamlit_app.py` et lancez :

```bash
streamlit run streamlit_app.py
```

L'application ouvrira automatiquement une interface web dans votre navigateur par défaut.

---

## 📁 Structure attendue

- `streamlit_app.py` : interface utilisateur Streamlit
- `Clustering_BERTopic.py` : fonction `pipeline_bertopic(...)`
- Un dossier `Embeddings/` et `Clusters_CSV/` seront créés automatiquement lors de l'exécution

---

## 📄 Données d'entrée

Un fichier `.csv` contenant une colonne texte à analyser (par défaut `"text"`).  
L'application vous permet de sélectionner cette colonne via l'interface.

---

## ✨ Fonctionnalités

- Choix du modèle d'embedding (MiniLM, MPNet, etc.)
- Sélection entre clustering HDBSCAN ou KMeans
- Réglage du nombre de clusters, composantes PCA, etc.
- Visualisation interactive des clusters avec Plotly
- Export des résultats par cluster dans des fichiers `.csv`

---

## 🧠 Auteur

Projet développé par Xisco Moncet - 2025
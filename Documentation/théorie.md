#Embedding et Réduction de Dimensionnalité dans BERTopic  

##1. Introduction  
L'**embedding** est une étape cruciale dans BERTopic. Il convertit les textes en représentations vectorielles denses, capturant **le sens** et **le contexte** des mots.  

Le pipeline global suit ces étapes :  
1. **Conversion du texte en embeddings** avec des modèles NLP avancés.  
2. **Réduction de dimensionnalité** avec UMAP.  
3. **Clustering des vecteurs** avec HDBSCAN.  

---

##2. Modélisation Mathématique de l'Embedding  
Un texte \( T \) de longueur \( n \) est une suite de mots :  
\[
T = (w_1, w_2, \dots, w_n)
\]
Chaque mot \( w_i \) est transformé en un vecteur dans un espace de dimension \( d \) :  
\[
\mathbf{v}(w_i) \in \mathbb{R}^d
\]
Le texte \( T \) est alors représenté par une matrice :  
\[
\mathbf{V}(T) = [\mathbf{v}(w_1), \mathbf{v}(w_2), \dots, \mathbf{v}(w_n)]
\]
Puis, un **vecteur unique** est obtenu pour représenter l’ensemble du texte :  
\[
\mathbf{v}(T) = f(\mathbf{V}(T))
\]
où \( f \) est une fonction d’agrégation (ex: moyenne pondérée, BERT pooling).  

---

##3. Modèles d'Embedding Utilisés  

BERTopic permet d’utiliser plusieurs méthodes d’embedding, avec une forte préférence pour les modèles **contextuels modernes** comme BERT.  

###**Anciennes Méthodes : Word2Vec et TF-IDF**  
Avant l’apparition de BERT, les techniques comme **Word2Vec** et **TF-IDF** étaient populaires mais présentaient des **limites** :  
- **Word2Vec** : transforme chaque mot en un vecteur basé sur son contexte, mais les mots partagent un unique vecteur quelle que soit leur position.  
- **TF-IDF** : repose uniquement sur la fréquence des mots et ignore complètement le contexte sémantique.  

###**Méthodes Modernes : SBERT et BERT**  
Les modèles **transformers** comme BERT et SBERT résolvent ces limites :  

####**1. Sentence-BERT (SBERT)**
SBERT optimise les embeddings via une fonction **triplet loss** :  
\[
\mathcal{L} = \sum_{(x, x^+, x^-)} \max(0, d(f(x), f(x^+)) - d(f(x), f(x^-)) + \text{margin})
\]
où :
- \( x \) est une phrase d’entrée.
- \( x^+ \) est une phrase similaire.
- \( x^- \) est une phrase différente.
- \( d \) est une métrique de distance (cosinus, euclidienne).

Grâce à cette optimisation, **SBERT capture les relations entre phrases**, ce que Word2Vec ne peut pas faire.  

####**2. BERT Standard**
BERT produit un **ensemble de vecteurs** pour chaque token, que l’on peut agréger via :  
- **[CLS] Token** : utiliser directement le premier token de BERT.  
- **Pooling Moyenne** : moyenne des embeddings des tokens.  

Avec ces modèles, **le même mot peut avoir un embedding différent selon son contexte**, contrairement à Word2Vec.  


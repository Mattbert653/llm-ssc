- **LDA** :

  - Méthode statistique qui identifie des sujets en supposant que chaque document est une combinaison de sujets et que chaque sujet est une combinaison de mots avec différentes probabilité
  - Génère des distributions de probabilités pour chaque document sur plusieurs sujets.
  - Points négatifs : Difficulté avec données courtes comme des tweets

- **NMF** :
  Décomposition d'une matrice de termes-document en deux matrices de rang inférieur, NMF peut capturer des structures thématiques. Performances ~ LDA

- **Top2Vec** :  
   Cette méthode apprend des vecteurs de mots et de documents pour identifier des sujets sans nécessiter de prétraitement intensif. Elle a démontré une capacité à capturer des sujets plus cohérents dans des données courtes.

- **BERTopic** :
  En combinant des modèles de langage pré-entraînés avec une technique de regroupement, BERTopic a montré une performance supérieure en extrayant des sujets plus cohérents et spécifiques.​

source : [Articles : "A Topic Modeling Comparison Between LDA, NMF, Top2Vec, and BERTopic to Demystify Twitter Posts"](https://www.frontiersin.org/journals/sociology/articles/10.3389/fsoc.2022.886498/full)

## méthode de clustering

| Méthode                                    | Quand l’utiliser ?                                                             | Avantages                              | Inconvénients              |
| ------------------------------------------ | ------------------------------------------------------------------------------ | -------------------------------------- | -------------------------- |
| **HAC (Clustering Hiérarchique)**          | Si on veut **comprendre les relations** entre textes et **ne pas fixer K**     | Interprétable, bon pour petits corpus  | Lent sur grands datasets   |
| **K-Means**                                | Si on connaît **K ou on peut l’estimer**                                       | Rapide, simple                         | Doit fixer K à l'avance    |
| **DBSCAN**                                 | Si les clusters ont des **tailles variées et que certains textes sont isolés** | Détecte les anomalies, pas besoin de K | Sensible aux paramètres    |
| **Spectral Clustering**                    | Si les relations entre textes sont **complexes**                               | Bon pour des clusters non linéaires    | Plus lent que K-Means      |
| **BERT + Clustering (ex: UMAP + HDBSCAN)** | Si on veut des **clusters de haute qualité avec NLP avancé**                   | Capture mieux le sens des phrases      | Complexe à mettre en place |

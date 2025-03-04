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

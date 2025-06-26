# Compte rendu

## Vendredi 14 février

- Première rencontre en visio, avec nos encadrants.
- Présentations de chacun, explication des différents axes que l'on pourra suivre.
- Mise en place de réunions toutes les deux semaines environ.

## Mardi 18 février

- Choix d'un axe parmi quatre :
  - Découvrir le _topic analysis_ en NLP et réfléchir à implémenter une étape de non-supervisé.
  - Travailler sur des méthodes.
  - Début de la planification du travail.
- Création d'un serveur Discord pour faciliter la communication avec les encadrants.
- Réunion prévue le **jeudi 20 février** à Télécom pour présenter le planning aux encadrants.
- Recherche documentaire basée sur les ressources fournies par les encadrants.
- Utilisation de la bibliothèque Python **BERTopic** :
  - Elle facilite l'identification des thèmes principaux dans un corpus de texte.
  - Actuellement, _Active Tigger_ est uniquement supervisé. L'idée est donc d'intégrer une fonctionnalité d'analyse de sujet non supervisée.

## Mercredi 19 février

- Première proposition après le choix de l’axe :
  - Découvrir le _topic analysis_ en NLP et réfléchir à implémenter une étape de non-supervisé.
- Séquencement de l’axe en plusieurs sous-axes :
  1. Identification des différentes méthodes existantes pour l’analyse de données textuelles (_topic analysis_).
  2. Expérimentation de différentes méthodes en Python (création d’un corpus de test, etc.).
  3. Prise en main du traitement des données.
  4. Choix d’une méthode robuste et efficace.
  5. Implémentation sous forme de fonction.
  6. Design du panel client sur l’application et mise en production/test avec des utilisateurs.
- Il y a donc **six sous-axes à gérer jusqu'en juin**, séquencés uniformément.
- Prise en main de BERTopic pour mieux comprendre les enjeux du sujet (comment mieux nettoyer le texte, des thèmes un peu hasardeux)

## Jeudi 20 février

- 1ère réunion en présentiel à l'ENSAE avec les trois encadrants.
  - Découverte des laboratoires
  - Présentation un peu plus en profondeur du sujet, des outils actuels et de l'organisation globale du projet
  - Première présentation de notre planning aux encadrants
  - Différents retours et améliorations possibles de notre planning

## Mardi 4 mars

- **Théo** :  
  [Copie du git de nos encadrants](https://github.com/emilienschultz/activetigger/blob/main/README.md) Le projet ActiveTigger est consutruit sur une architecture client/serveur :

  - Serveur (API) : Le serveur est développé avec FastAPI
  - Client (Frontend) : Le client est une application web développée avec React.  
     J'ai dans un premier temps installer l'API python, créée un environnement virtuel (python 3.11) lancé le serveur... Ensuite j'ai installé le frontend React.  
     Création d'un compte utilisateur sur activetigger, création de notre projet directement sur le site. Il nous reste à mettre des corpus de texte sur notre projet. Choix encore à determiner.  
     Premier corpus de texte sur des paroles de rap américain. Ajout d'un programme pour enregistrer le .csv que l'on ajoutera à notre projet.  
     Programme python calculant le nombre de tokens de chaque texte présent dans un fichier csv.  
     Comparaison de 4 Méthodes possibles pour le **Topic Modeling** :
    1. Latent Dirichlet Allocation (LDA)
    2. Non-negative Matrix dactorization (NMF)
    3. Top2Vec
    4. BERTopic

- **Matthieu** :
  Nous avons commencé à apprendre les différentes méthodes grâce à la documentation fourni par nos encadrants. J'ai pu découvrir une comparaisons des 4 méthodes : Latent Dirichlet Allocation (LDA),Non-negative Matrix dactorization (NMF), Top2Vec, BERTopic. Ces 4 méthodes présentes des avantages différents mais les deux premières sont moins robuste sur des textes cours comme les tweets. Nous allons investir notre temps sur Bertopic qui semble être la méthode la plus optimale.
- **Xisco** :
  Reprise de BERTopic en vue de pouvoir former un corpus de texte;
  Approfondissement de la théorie et de la bibliothèque pour l'utiliser en profondeur
- **Jules** :
  Lecture de la bibliographie

## Mardi 11 mars

- **Théo** :
  Implémentation d'un test de la méthode LDA pour essayer de comparer avec les autre méthodes. Problème : CountVectorizer n'accepte que 'english' comme valeur pour stop_words.
  [Résultat du programme](./Documentation/Images/Resultat_LDA.png) bizarre, les topics sembles identiques. Semble logique car la méthode LDA n'est pas optimale sur des textes plutôt courts, car méthode statistique.  
  Ajout d'une méthode pour trouver les topic sur le corpus rap à l'aide de la méthode que **Xisco** a implémenté. Il faut encore ajuster le format, pour avoir un retour du programme plus propre. Mais il semble que la méthode soit eefectivement meilleure pour les textes courts.
- **Xisco** :
  Documentation sur BERtopic et quelques features (SBERT et LDA), préparation pour un futur nettoyage de texte.
- **Jules** :
  Lecture de la documentation Bertopic et de la bibliographie. Tentative de faire fonctionner Activetigger.

- **Réunion avec les encadrants à l'ENSAE** :
  Explications et réctifications sur ce que nous avons compris des différentes méthodes. Explication de l'apprentissage non supervisé et comment il peut être complémentaire à l'apprentissage supervisé.

## Mardi 18 Mars

- **Théo** :
  Implémentation d'une première méthode de clustering sur notre corpus. Prétraitement du texte, vectorisation du texte avec Bert, clustering, affichage. La méthode est encore à travailler, c'est un peu un tas de couleur, on n'y comprend pas encore grand chose, **a retravailler**  
  [ **Voir le résultat.**](./Documentation/Images/cluster.png)
  Amélioration : passage en 2D, l'ancien programme passait les vecteurs en 5D, le résulatt est un peu mieux mais reste à être améliorer.
  [**Voir le résultat**](./Documentation/Images/clusterV2.png)
  Nouveau programme implémenté, cluster avec des tags générés par `TF-IDF`, les clusters sont détectés avec `HDBSCAN` et pour la visualisation on utilise `UMAP`. Les tags ont d'abord été créé selon la colonne d'explication du texte. J'ai implémenté une deuxième version avec des groupes de tags, "rue", "amour" etc... Mais il faut une large panoplie de mot pour que cela touche tous les textes.  
   Deuxième test avec la colonne completion du corpus de texte. Je faire un mix des deux approches : Extraire les mots-clés des paroles de rap (text) → Pour capturer le vrai vocabulaire du rap. Utiliser la colonne "completion" pour affiner les tags → Pour catégoriser le contenu.  
   L'affinage a bien marché, chaque texte de rap possède un tag. Il reste un problème, les textes ne sont pas proches dans le plan `UMAP`.
  - `BERT` génère des vecteurs de 384 dimensions
  - Réduction à 2 dimension -> perte d'information
  - Deux textes proches en dimension 384 peuvent ne plus l’être en 2D
    Je vais essayer de passe en 5 dimensions puis afficher en 2D.

- **Matthieu** :  
  Première implémentation naive de méthode de pré-traitement de texte pour essayer de comprendre comment cela fonctionne. Il faut pouvoir "normaliser le texte c'est à dire qu'il soit tout en minuscule, sans accent ni appostrophes... On utilise `Regextokenizer`.  

- **Jules** :  
  Pour aider matthieu avec le pré-traitement, j'ai essayé de créer des coprus de texte, un peu plus court pour pouvoir voir les résultats du programme.   

- **Xisco** :  
  J'ai commencé à m'interresser à `BERTopic`, avec des premières implémentation un peu naives, pour l'instant les résultats ne sont pas forcément concluant, mais je comprendzs un peu mieux comment cela fonctionne.

## Mardi 25 mars

- **Théo** :
  Dans un premier temps je me suis un peu documenté sur [la méthode de clustering](./Documentation/HDBSCAN.md) : `HDBSCAN`. J'ai ajouté la lecture de l'article dans documentation.
  Je me suis aussi documenté grace à une [vidéo d'un prof de fac](https://www.youtube.com/watch?v=DanM3sJqkYo&ab_channel=MASTER2SISEDATASCIENCE), à propos de clustering et de la biliothèque `PyCaret`.
  Ensuite j'ai retravaillé sur mon code de clustering. il y avait un gros problème : **le pré-traitement des textes**. j'ai donc retravaillé sur ce pré-traitement. C'est à dire, enlever les stop-word (mots inutiles à la compréhension globale du texte), les caractères spéciaux, les majuscules... Par ailleurs, la méthode que j'avais implémenté était supervisée, je crééait moi même les tags etc. Là, la méthode est complétement différente. J'ai donc fait un 3-ème programme (`ClusterV3.py`). Le résultat est beaucoup plus parlant on voit réellement 2 gros clusters et deux autres plus petits.  
   Pas de recouvrement car le clustering est fait dans le plan factoriel et non d'abord le clustering dans l'esspace vectoriel de départ. Présence de "bruit" tout autour avec le cluster = -1 :
  [Résultat du programme](./Documentation/Images/Résultat_ClusterV3.png)

- **Matthieu** :
  Aujourd'hui j'ai essayé de créer un code python pour récupérer des tweets avec un thème donné et ainsi créer un corpus de tweet. J'ai commencé par essayer des scraper les tweets sans API avec snscrape. J'ai eu beaucoup de problèmes lié à MacOS et j'ai passé beaucoup de temps à essayé de régler de erreurs un peu incompréhensible. J'ai aussi essayé de le montrer à ChatGPT mais lui non plus ne m'a pas aidé. J'ai alors pris une API tweeter gratuite et j'ai changé mon code. J'avais d'abord fixé un trop grand de tweet donc je me suis fait ban 15 minutes. Ensuite je suis passé à 100 tweets et ça a fini par marché. Le tout est rassemblé dans un ficher CSV. Le fichier python s'appelle Récupération_tweets.  

- **Jules** :  
  Nouveaux corpus de textes.

- **Xisco** :  
  Travail sur la pipeline sur ce que j'avais compris de l'extraction des textes. Utilisation de `TF-IDF`, qui ne compte pas seulement la fréquence d'apparition des mots.
## Mercredi 26 mars

- **Théo** :  
  Ajout d'un notebook, bien commenté pour le programme, en vue d'une réunion demain avec nos encadrants que j'ai demandé, afin qu'ils puissent nous en dire plus sur le programme. Ce sera notre format de rendu pour l'évaluation intermédiaire.  
  J'ai aussi ajouté quelques modifications à la pipeline pour créer une fonction qui n'affiche pas les cluster = -1 car inintéressant. Pour montrer qu'il inintéressant, j'ai ajouté une fonction à ma pipeline pour choisir une ligne pour chaque cluster dans ma `dataframe` et monter un texte du cluster -1, **voir le tebleau plus bas**.
  J'ai essayé avec le modèle `all-MiniLM-L12-v2` de vectoriser les textes plutôt que `all-MiniLM-L6-v2`, le résultat n'est pas bon du tout. Pourquoi ? Je pense que c'est parce qu'on double la dimension, [selon la page web que j'ai trouvé ](https://www.sbert.net/docs/sentence_transformer/pretrained_models.html) il y 12 couches de traitement des données pour `all-MiniLM-L12-v2` tandis qu'il y en a que 6 pour `all-MiniLM-L6-v2`. La dimension des vecteurs est donc doublé ce qui fait que la réduction de dimension est beaucoup plus brutal. Il y aussi sûrement plus de sensibilité au bruit.  
  Pour donner un ordre d'idée de ce que nos `dataframe`représente et pourquoi cluster = -1 ne nous intéresse pas :

| text                                                                          | clean_text                                              | x     | y     | cluster |
| ----------------------------------------------------------------------------- | ------------------------------------------------------- | ----- | ----- | ------- |
| Oh, yeah, Oh, yeah Oh, yeah Oh, wooh!                                         | yeah yeah yeah wooh                                     | -0.18 | -0.49 | -1      |
| Ooh-oh, tap in to the frequency, light Ooh-oh, tap in to the frequency, light | oohoh tap frequency light oohoh tap frequency light     | -0.28 | 0.03  | 3       |
| 90 ContributorsAll Day Long Lyrics Yup And we back (Igh) Na-na-na (Igh)       | contributorsall day long lyrics yup back igh nanana igh | -0.16 | -0.56 | 0       |

- **Matthieu** : 
  Implémentation de la fonction de pré-traitement des textes dans la pipeline. Cela permettra d'avoir une meilleure extraction des mots clés.

## Jeudi 27 mars

- **Théo** :  
  Aujourd'hui j'ai seulement terminé ce que j'avais commencé à faire hier : essayer de visualiser les cluster en 3D pour regarder ce que ça fait, savoir s'il y a moins de bruit etc ... (ajout d'une fonction `affichage_clusters_3d` et `reduce_dimension_3D`qui est en fait la même que `reduce_dimension` mais avec un parmamètre différent)

- **Groupe** : Réunion à l'ENSAE avec les encadrants  
  Plusieurs points à prendre en considération :
  1. Déjà, notre pipeline est bonne, modulo quelques améliorations que l'on expliquera juste en dessous. Nous avons en faite fait en plusieurs fonction que fait `BERTopic`, [voir les briques sur cette doncumentation](https://maartengr.github.io/BERTopic/getting_started/tips_and_tricks/tips_and_tricks.html), dans sa propre pipeline. Mais c'est bien, cela nous permet de comprendre ce que l'on fait aux textes, pas seulement d'appliquer une bibliothèque, et faire subir un enchainement de traitement sans rien comprendre.
  2. Concernant le code : il y a 2-3 points à revoir. Déjà,le pré-traitement des textes. Le modèle `all-MiniLM-L6-v2` est entrainé sur des textes qui ne sont pas traités, car il a besoin du contexte. On va donc reprendre ce point. De plus, la réduction de dimension est trop brutal, avant le clustering fait par `HDBSCAN`. On va d'abord passer à une dimension de 6 à 9 (avec plusieurs test pour voir celle optimale). Puis avec ces clusters, faire le pré-traitement et récupérer les mots clé pour avoir le thème du cluster. Puis enfin pour l'affichage, on repasse à 2 et 3 dimension pour que l'on puisse l'afficher sur la page.
  3. Pour la suite, on va essayer d'implémenter une fonction avec uniquement la bibliothèque `BERTopic` pour faire tout ce que l'on fait mais juste avec des paramètre à changer. On va utiliser la source plus haut pour comprendre mieux comment cela marche. On pourra alors comparer les 2 méthodes.
  4. Finalement, par la suite (c'est prévisionnel) il faudrait pouvoir l'implémenter dans le backend de leur site web **ActiveTigger** et aussi faire le fronted de notre page.



## Vendredi 28 mars

- **Théo** :  
  Aujourd'hui je me suis occupé d'essayer d'apporter les modfificqtions que nos encadrants nous ont conseillé. Ce qui est bien avec ma pipeline, c'est que toutes les fonctions sont créées, il ne reste qu'à les appeler au bon moment dans le bon ordre. Ici c'est ce que j'ai fait il n'y avait pas besoin de gros changements. J'ai rencontré plusieurs problème :
  1. Au début, j'ai jutse applique le plongement des textes en vecteur sur "texte" et pas "clean_texte", ce qui m'a donné énormément de cluster très petits: [Premier résultat](./Documentation/Images/Cluster_sans_trait.png)
  2. Ensuite, j'ai réduit d'abord à 7 dimensions, puis appliqué `HDBSCAN`puis `TF-IDF`sur "clean_text", puis re-réduire à 2 dimension. Mais cela n'a donné que 2 clusters absolument pas séparé, dont un qui est considéré par `HDBSCAN` comme du bruit. Pas du tout concluant.
  3. J'ai donc fait plusieurs tests, surtout sur les dimensions : un coup 6, un coup 9...
  4. Finalement après avoir changé la taille minimale des cluster, en l'augmentant de 5 à 15 (après plusieurs tests), cela a donné quelque chose de beaucoup plus concluant.  
     Pour avoir un bon résultat il faut donc jouer sur 2 paramètres: la dimension que l'on utilise pour le clustering et la taille minimale des clusters. On va donc les faire varier pour avoir la paire optimale. J'ai vite remarqué quelque chose : c'est long. Il faut à chaque fois refaire les embeddings, donc j'ai fait en sorte que les embeddings soient enregistrés dans le fichier et réutilisable à chaque fois. Mais c'est toujours très long. J'ai commencé à implémenter un programme, `counter_cluster.py`, permettant d'automatiser les changements de paramètre et compter le nombre de cluster ainsi que le nombre de texte par cluster. Ainsi, en sachant le nombre de cluster et le nombre de texte par cluster je pourrais savoir quelle est la paire de paramètre à choisir. Je finirai plus tard son implémentation, je ne sais pas encore trop comment faire pour limiter le nombre d'opération...

## Vendredi 4 avril

- **Théo** :  
  Aujourd'hui j'ai modifié le programme, en changeant le modèle pour l'embedding, j'ai utilisé `gtr-t5-large`qui est un modèle plus approprié pour les textes de rap, d'après ce que j'ai lu, car il est entrainé sur ces types de textes avec de nombreuses répitions, des contr&action de l'argo. Le programme tourne beaucoup plus longtemps avec ce modèle (15 à 20 mins), mais comme je conserve les embeddings dans le dossier test, je peux le relancer ensuite et il durera moins longtemps.  
  Par ailleurs, j'ai ajouté de nouveaux `stops-words` pour la recherche de mots clés des clusters avec `TF-IDF`.
  J'ai finalisé le programme pour compter le nombre de cluster et de texte par cluster. Il tourne plutôt rapidemment, la complexité peut peut-être être amélioré, je le retravaillerai. Par contre l'affichage dans la console n'est pas forcément optimal, je vais sûrement changer cela, en créant un csv pour que ce soit beaucoup plus lisible.

## Samedi 5 avril

- **Théo** :  
  J'ai modifié le git afin qu'il soit plus clair, avec un dossier **Tests**, qui récapitule par où nous sommes passés pour arriver aux programmes dit "finaux", un dossier, **TextClusteringProject** qui contient les programmes et notebook les plus importants, le dossier **Data** composé de 2 sous-dossier, un pour les corpus de textes l'autres pour les programmes utiles pour les corpus de textes et finalement un dossier **Documentation** qui n'a pas changé.  
  Je compléterai le `README.md` afin d'expliquer comment naviguer dans notre **gitlab**, avec les explications des différents dossiers etc...

## Mardi 8 avril

- **Théo** :
  J'ai aujourd'hui essayé une nouvelle méthoed de clustering avec `KMeans`, une méthode qui demande de choisir le nombre de cluster avant. Le résultat est beaucoup mieux qu'avec `HDBSCAN`. On peut voir qu'il y a un chevauchement des cluster. Cette fois-ci je fais le clustering dans l'espace vectoriel de dimension 7, puis lorsque je réduis la dimension et que je projette avec `pca`, les clusters peuvent potentiellement se chevaucher. [Résultat avec KMeans pour 3 clusters](./Documentation/Images/KMeans-3.png).  
   J'ai aussi mis à jour le [notebook](./TextClusteringProject/NoteBook_Clustering.ipynb) avec les nouvelles fonctionnalités ajouté à ma pipeline.
  La pipeline est maintenant finie, modulo quelques améliorations. On s'attaque mainteant à l'implémentation d'un clustering utilisant entièrement la biliothèque `BERTopic` pour comparer. J'ai commencé à me documenter sur [la bibliothèque BERTopic](https://maartengr.github.io/BERTopic/getting_started/quickstart/quickstart.html#saveload-bertopic-model). C'est effectivement beaucoup plus rapide que ma pipeline. J'implémenterai demain le programme.

-**Matthieu** :  
  Je me suis renseigné sur les différences principales entre `kmeans`et `hdbscan` pour pouvoir savoir la méthode optimale et celle sur laquelle se concentrer.


## Mercredi 9 avril

- **Théo** :  
  J'ai bien implémenté le programme avec la bibliothèque `BERTopic`, le résulat est bon et rapide. J'enregistre à chaque fois les embeddings et les les entrainements du modèle, que je mets dans des dossiers appelé Modèle et emeddings, avec des noms qui s'adaptent selon les paramètres que j'utilise dans le programme.

-**Xisco** : 
  Je n'arrive pas à bien faire fonctionner la recherche de mots clés et de thèmes. Des mots encore creux sont là.


## Jeudi 10 avril

- **groupe (Théo, Xisco, Matthieu et Jules)** :  
   Nous sommes allés à l'ENSAE pour voir nos encadrants et faire une réunion. Nous avons parlé du planning et de où on en était, comment nous nous sentions par rapport au travail, à la répartition des tâches etc ... Pour nous tous semble bien se passer nous avons le sentiment de bien avancer et les tâches sont bien réparties (même si chacun apporte un peu de sa touche à tous ce que les autres font).  
   Nous avons aussi discuté des attentes finales de nos encadrants (clients). La forme que prendrait notre rendu, ce que l'on demandé en entré au client et ce qu'il souhaitait recevoir. On a bien compris que si nous souhaitons finaliser notre travail il faudrait sacrifier quelques aspects, ne pas pousser les fonctionnalités trop loin. Nous ferons une réunion entre nous (élèves) pour envisager notre rendu.

## Mardi 15 avril

- **Théo, Xisco, Matthieu et Jules** :  
  Réunion pour se mettre d'accord sur les aspects qui nous reste à travailler pour l'implémentation sur notre site final. Ce que l'on va demander en entrée, ce qu'il recevra en sortie. On a défini les différentes méthodes pour les étapes du clustering de texte, méthodes qui peuvent encore changer.

- **Xisco** :
  Ajout d'une documentation complète du git bertopic pour mieux comprendre et pouvoir utiliser.

- **Théo** :  
  Modification du programme `Clustering_BERTopic.py` avec **Jules** , il faut encore faire quelques changements, notamment sur le thème de chaque cluster le résultat n'est pas bon, je pense savoir d'où ça vient je vais essayer de travailler la dessus aujourd'hui et demain.

- **Jules** :
  Modification du programme `Clustering_BERTopic.py` avec **Théo**

- **Matthieu** :  
  Ajout de textes politiques : Recherche et ajout de discours politiques issus des élections présidentielles américaines depuis 25 ans.
  Constitution progressive d’un corpus structuré couvrant plusieurs cycles électoraux. L’objectif est d’analyser les thématiques abordées par les candidats à travers le temps.
  Les textes seront vectorisés avec BERT pour permettre une classification automatique par clustering. Cette analyse thématique servira à comparer les priorités politiques selon les époques, à repérer les évolutions du discours et à identifier des groupes de thèmes récurrents ou émergents.

## Mercredi 16 avril

- **Théo** :  
  Comme prévu hier avec **Jules** , j'ai modifié le programme `Clustering_BERTopic.py`de telle sorte que l'analyse des topics soit bien faite cette fois. Par ailleurs, j'ai nettoyé un peu mon script, j'en ai fait une fonction ce qui est beaucoup plus clair et attendu pour le frontend de notre site. J'attends un nouveau corpus de texte pour faire de nouveaux testes du programme et apporté les modifications nécessaires.

## Jeudi 17 avril

- **Théo** :  
  Avec les corpus que **Matthieu** et **Jules** ont (respectivement sur X et Youtube) fait j'ai rencontré un problème pour la lecture du .csv : `pandas.errors.ParserError: Error tokenizing data. C error: Expected 1 fields in line 3, saw 2`. Il faut que je trouve la source de l'erreur. Il est important que pour n'importe quel corpus qui contient une colonne de nommé "text" le programme fonctionne.

- **Xisco** :  
  Utilisation de nouveaux corpus : des commentaires sur instagram à l'aide de notre encadrant.

## Mardi 29 avril

- **Groupe (Xisco, Matthieu, Jules, Théo)** :  
  Réunion entre nous, pour s'organiser sur le projet durant le P4, et faire un retour sur notre avancé sur le planning.

## Lundi 5 mai

- **Xisco** :  
  Travail sur le scrapping de commentaire youtube dans l'objectif de créer un corpus de textes.
  Le code sur youtube fonctionne, le scrapping a permis de donner des csv.

- **Théo** :  
  Sous les conseils de nos encadrants, il faut changer la méthode `euclidean` de `hdbscan`. Il faut maintenant chercher quelle est bonne méthode. Je n'ai pas encore réussiv à trouver quelle méthode utiliser.  
  J'ai aussi modifié `Clustering_BERTopic`pour qu'il renvoie un autant de csv qu'il y a de cluster, avec les textes de chaque cluster pour les trier.

- **Matthieu** :  
  Avancement du rapport sur les enjeux environnementaux et sociétaux : Rédaction d'une nouvelle section du rapport dédiée à l’analyse des enjeux environnementaux et sociaux liés au projet.
  Développement des impacts potentiels du numérique sur l’environnement (consommation énergétique, obsolescence des équipements, stockage des données) ainsi que les aspects sociétaux (accessibilité, inclusion, fracture numérique).
  Cette partie vise à montrer une prise en compte responsable des problématiques actuelles dans la conception du projet.

  J'ai également scrapé des commentaires sur youtube afin de continuer de constituer le corpus de texte.

- **Jules** :
  Scrapping de commentaire youtube dans l'objectif de créer un corpus de textes sur des vidéos politiques et shorts youtube.
  Utilisation de ces fichiers csv pour le clustering avec **Théo**.

## Mardi 6 mai

- **Théo** :  
  Modification de `counter_cluster.py`pour pouvoir trouver les paramètres optimaux. J'ai remarqué aussi qu'il y avait des erreurs dans l'enregostrements des embeddings.

- **Xisco** :
  Travaille sur le scrapping de commentaire sous les vidéos youtube (retrait des smileys notamment)

- **Matthieu** :  
  travail sur `counter_cluster.py` et `Clustering_BERTopic` pour que tester différents paramètres sur les cluster. constat qu'il existe une limite à partir de laquelle les cluster sont très imprécis.

-**Jules** :  
  Documentation sur l'impact des différents paramètres comme la taille miniamle des clsuetrs etc, afin de pouvoir comparer avec le programmes `counter_cluster.py` 

## Lundi 12 mai

- **Matthieu** :  
  j'ai travaillé sur le rendu des enjeux sociiaux et environnementaux de notre projet, ajout de l'article du monde qui utilise notre outils.
  J'ai également commencé le site internet qui va permettre de livrer le produit à nos encadrants.

- **Théo** :  
  J'ai essayé de retravailler la `metric`pour `hdbscan`. J'ai trouvé qu'il fallait utiliser `cosine`, mais le résultat n'est pas bon. j'ai essayé de changer les types de mes embeddings mais ça ne fonctionne pas. On va rester donc sur `kmeans`la méthode la plus optimale.

- *Xisco** :
  Fin de la rédaction du rapport environemental.

## Lundi 26 mai

- **Matthieu** :
  J'ai travaillé sur le site web que nous allons rendre à nos encadrants. J'utilise d'après leur conseil l'application streamlits.
  Le développement avance bien, le site a pour vocation d'envoyer une entrée des textes et d'en sortir les thèmes principaux en sortie.

- **Théo** :  
  Amélioration de la recherche de thème dans [Clustering_BERTopic](./TextClusteringProject/Clustering_BERTopic.py). Il suffisait de réduire l'impact de la fréquence des mots (longues recherches sur le fonctionnement de cTF-IDF).
  ```python
    ctfidf_model = ClassTfidfTransformer(
    reduce_frequent_words=True )  # Réduit l'impact des mots trop fréquents
  ```
- **Xisco** et **Jules** :
  Début de l'implémentation de notre fonction via streamlit (Début de la phase de création du frontend pour l'outil activetrigger)

## Lundi 2 juin

- **Xisco** :
  Mise en place compléte du frontend via streamlit dans le dossier streamlit_app comme vu avec les encadrants

- **Théo** :  
  Adaptation de certains aspects de la fonction [Clustering_BERTopic](./TextClusteringProject/Clustering_BERTopic.py) pour l'adapter à streamlit.

## Lundi 9 juin

- **Théo et Jules** :  
  Ajout d'une partie explicative du fonctionnement de notre app, en en-tête de notre app.  
  J'ai aussi modifier le [README.md](./README.md) afin d'expliquer comment lancer l'app en local si on le souhaite.

## Mardi 10 juin

- **Groupe(Xisco, Matthieu, Jules, Théo)** :  
  Réunion avec les encadrants.

- **Jules** :
  rédaction du compte rendu de la réunion

- **Xisco** :  
  Quelques petites modifications esthétiques sur l'app

## Mercredi 11 juin

- **Théo** :  
  Comme nos encadrants nous l'ont fait remarqué, j'ai modifié [Clustering_BERTopic](./TextClusteringProject/Clustering_BERTopic.py) pour pouvoir choisir la langue du corpus de texte que l'on va mettre en entrée.  
  Aussi, il y avait un problème, j'entrainais le modèle de plongement sur des textes déjà nettoyé ce qui ne va pas j'ai donc arrangé ça.  
  Finalement j'ai amélioré le résultat de la projection pour avoir les thèmes affichés directement.  
  Modifcation de nouveau du programme afin d'améliorer l'option "français". J 'ai eu des problèmes par rapport auxx stop_words qu'il fallait qu eje règle. J'ai aussi amélioré la recherche de thème.

- **Jules** :
  Intégration des retours de la réunion avec les encadrants :
  - Travail sur la **vulgarisation des résultats** dans l'application et le poster, pour que le fonctionnement soit compréhensible par tous (y compris sans compétences en NLP).
  - Relecture du rapport avec un focus sur la **formulation des enjeux sociaux** :
    - Correction de la formulation trop forte autour de l'“objectivité” des modèles.
    - Mise en avant de la **réplicabilité** et de la **formalisation**, tout en étant humble sur les limites.
  - Participation à la reformulation de la conclusion du rapport :
    - Suppression de la dernière phrase ("le modèle de langue est construit sur des données") jugée floue.
  - Contributions à l’**exemple d’utilisateur-type** :
    - Proposition du persona : _Lucie, analyste musicale spécialisée en chanson française_.
  - Travail avec l'équipe sur la **présentation Streamlit** :
    - Ajout d’éléments visuels engageants ("paillettes").
    - Rédaction de **contexte pédagogique** pour justifier les choix (bilinguisme FR/EN, paramètres de clustering, etc.).
  - Préparation du **déploiement final** :
    - Relecture du poster avant impression.
    - Préparation logistique pour la présentation de l'application lundi, à l’occasion de la semaine Artishow.

## Samedi 14 juin

- **Théo** :  
  Modification de [la pipeline utilisée par l'app](./streamlit_app/Clustering_BERTopic.py) et aussi forcément [l'app web](./streamlit_app/streamlit_app.py) afin qu'elle puisse proposer un choix de langue au début et aussi qu'elle soit à jour avec les dernières modifications ajoutées ces derniers jours.

- **Jules** :
  première version du poster

## Lundi 16 juin

- **Xisco** :
  Déployement de l'app streamlit sur un serveur jupyter en vu de créer un qr code pour accéder à notre future démo en ligne.

- **Jules** :
  Retour des encadrants sur le poster et finalisation

## Lundi 23 juin

- **groupe** :  
  Réunion avec les encadrants pour l'évaluation finale, seule date disponible avec eux.

- **Jules** :
  Rédation du compte rendu de la réunion avec les encadrants.

## Mardi 24 juin

- **Xisco** :  
  Amélioration de quelques points (contexte détaillé de l'app pour une utilisation plus intuitive) de l'interface streamlit (sur le serveur jupiter).

- **Théo** :  
  J'ai commencé a essayer d'implémenter la réduction de dimension avec `UMAP`, pour le moment ça ne donne pas toujours ds bons résultats.

- **Matthieu et Jules** :  
  J'ai comparé sur un grand nombre de corpus HDBSCAN et Kmeans pour voir si nous pouvions conclure sur un méthode plus efficace. Les résultats ne sont pas assez net.

## Mercredi 25 juin  

- **Théo** :  
  Finalisation de la méthode `UMAP`. Elle fonctionne bien, avant le problème était que je mixais les 2 méthodes de réduction de dimension sans le faire exprès...  
  J'ai donc ajouté cette méthode au frontend, on a maintenant le choix entre les 2 méthode de réduction de dimension.


- **Matthieu** :  
  En concertation avec les encadrants, pas besoin de conclusion entre les deux méthodes HDBSCAN et Kmeans mais nous pouvons proposer les deux méthodes avec une description de leur point fort et faible.

## Jeudi 26 juin  

- **Théo** :  
  J'ai finalisé l'implémentation de la méthode `hdbscan` qui fonctionne maintenant très bien, petite préférence maintenant pour celle-ci car cela donne des thèmes bien meilleurs et donc un meilleur clustering.   
  J'ai modifié la partie du programme qui enregistré automatiquement des csv, maintenant il y a un lien cliquable qui apparait pour pouvoir enregistré le fichier dans .csv dans ses téléchargements.

- **Jules** :
  J'ai récupéré des corpus sur hugging face et kaggle grâce à un programme (ces sites mettent à disposition des corpus afin d’entraîner les modèles dessus)
- **Xisco** :
Amélioration et test de HDBSCAN sur quelques csv.
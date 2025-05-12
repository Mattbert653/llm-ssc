## Rapport sur les enjeux environnementaux et sociaux du Projet LLM-SSC : 
# Enjeux sociaux : 
Nous utilisons des outils d’analyse automatique pour étudier des textes en sciences sociales. Ces sciences, traditionnellement, reposent sur l’interprétation humaine. Elles sont souvent subjectives, car chaque chercheur peut avoir sa propre lecture d’un texte. Avec notre projet, nous apportons une méthode plus systématique : les modèles de langage que nous utilisons transforment les textes en représentations mathématiques. Ensuite, nous les réduisons pour mieux les analyser et les regrouper en fonction de leurs similarités. Cela permet de repérer des tendances générales dans de vastes ensembles de textes, sans qu’un humain ne doive tout lire.

Un exemple parlant de cette méthode est l’étude publiée par *Le Monde* le 8 avril 2025, intitulée « Il n’y a pas d’obsession pour le genre dans les sciences sociales en France : une étude le démontre ». Le chercheur **Etienne Ollion** a montré que les débats sur l’obsession du genre étaient souvent exagérés. En réalité, la mention du genre dans les articles scientifiques est passée de 9 % en 2001 à 11,4 % en 2022. En utilisant une analyse automatique comme la nôtre, il a pu démontrer que cette légère augmentation ne justifie pas les polémiques. Cela montre que ces outils peuvent aider à clarifier les débats sociaux en se basant sur des faits.

Notre projet s’inscrit dans cette approche. Nous voulons utiliser les outils numériques pour mieux comprendre les textes et les discours, tout en restant rigoureux. Cependant, nous insistons sur un point important : les outils ne remplacent pas les chercheurs. Ils préparent les textes, les structurent, les organisent, mais c’est à l’humain de les interpréter et de les expliquer. Cette méthode permet de gagner du temps, d’être plus objectif, mais elle ne doit jamais remplacer la réflexion critique des chercheurs.

Nous pensons que cette méthode peut rendre les sciences humaines plus précises. Elle permet d’aborder des sujets sensibles avec des bases solides, en s’appuyant sur des données et des faits plutôt que sur des impressions ou des émotions.

# Enjeux environnementaux : 
Les grands modèles de langage, comme GPT-3, ont profondément transformé l’analyse de texte automatique. Cependant, cette révolution s’accompagne d’une consommation énergétique très élevée. Par exemple, entraîner GPT-3 a nécessité l’équivalent de 355 années-GPU (il aurait fallu qu’un seul processeur graphique (GPU) fonctionne sans s’arrêter pendant 355 ans) et a généré environ 52 tonnes de CO₂, ce qui correspond à plus de 120 allers-retours Paris–New York en avion (Patterson et al., 2021). D’autres travaux, comme ceux de Strubell et al. (2019), ont montré que même le réglage fin (fine-tuning) de modèles comme BERT peut entraîner des émissions significatives. Une simple adaptation de BERT pour une tâche spécifique, comme le question answering, peut produire 1,5 tonne de CO₂, soit les émissions annuelles d’un Français moyen pour le chauffage.

Face à cette réalité, notre projet s’inscrit dans une démarche de sobriété technologique. Plutôt que d’utiliser de grands modèles de type GPT-3, LLaMA ou PaLM, nous avons opté pour des modèles compacts mais performants. Parmi eux, MiniLM (33 millions de paramètres, ie, ce modèle d’intelligence artificielle utilise 33 millions de paramètres pour comprendre et traiter le texte) et GTR-T5 (\~335 millions). Ces modèles nous permettent de produire des représentations sémantiques de qualité tout en réduisant notre impact énergétique. Concrètement, leur consommation est jusqu’à 100 fois inférieure à celle des grands modèles, sans sacrifier la précision ni la pertinence des analyses.

En plus de cette sélection de modèles, nous avons intégré plusieurs pratiques pour réduire davantage notre empreinte écologique :

* Une mise en cache systématique des représentations pour éviter les recalculs inutiles à chaque exécution.
* Une réduction de dimension précoce (via des méthodes comme PCA ou UMAP), ce qui limite le poids des opérations ultérieures.
* Un regroupement (clustering) des textes sur des vecteurs réduits, ce qui permet d’éviter des algorithmes coûteux en O(n²).
* Une désactivation des inférences redondantes sur GPU ou cloud, en privilégiant un calcul local optimisé.

Ces choix ne se limitent pas à une simple optimisation technique. Ils reflètent une vision plus large : celle d’une intelligence artificielle responsable, capable de produire des résultats utiles et rigoureux tout en minimisant son impact environnemental. Nous prouvons ainsi qu’il est possible de concilier efficacité technologique et respect de la planète, en évitant les excès énergétiques souvent associés aux modèles de grande taille.

## Références :
[Strubell, E., Ganesh, A., & McCallum, A. (2019). Energy and Policy Considerations for Deep Learning in NLP. arXiv:1906.02243]
 (https://arxiv.org/abs/1906.02243)
[Patterson, D. et al. (2021). Carbon Emissions and Large Neural Network Training. Google Research]
(https://arxiv.org/abs/2104.10350)
[OpenAI (2020). GPT-3 Model Card.](https://beta.openai.com/docs/model-index-for-researchers)



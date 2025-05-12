## Rapport sur les enjeux environnementaux et sociaux du Projet LLM-SSC : 
# Enjeux sociaux : 
Nous utilisons des outils d’analyse automatique pour étudier des textes en sciences sociales. Ces sciences, traditionnellement, reposent sur l’interprétation humaine. Elles sont souvent subjectives, car chaque chercheur peut avoir sa propre lecture d’un texte. Avec notre projet, nous apportons une méthode plus systématique : les modèles de langage que nous utilisons transforment les textes en représentations mathématiques. Ensuite, nous les réduisons pour mieux les analyser et les regrouper en fonction de leurs similarités. Cela permet de repérer des tendances générales dans de vastes ensembles de textes, sans qu’un humain ne doive tout lire.

Un exemple parlant de cette méthode est l’étude publiée par *Le Monde* le **8 avril 2025**, intitulée **« Il n’y a pas d’obsession pour le genre dans les sciences sociales en France : une étude le démontre »**. Le chercheur **Etienne Ollion** a montré que les débats sur l’obsession du genre étaient souvent exagérés. En réalité, la mention du genre dans les articles scientifiques est passée de **9 % en 2001** à **11,4 % en 2022**. En utilisant une analyse automatique comme la nôtre, il a pu démontrer que cette légère augmentation ne justifie pas les polémiques. Cela montre que ces outils peuvent aider à clarifier les débats sociaux en se basant sur des faits.

Notre projet s’inscrit dans cette approche. Nous voulons utiliser les outils numériques pour mieux comprendre les textes et les discours, tout en restant rigoureux. Cependant, nous insistons sur un point important : les outils ne remplacent pas les chercheurs. Ils préparent les textes, les structurent, les organisent, mais c’est à l’humain de les interpréter et de les expliquer. Cette méthode permet de gagner du temps, d’être plus objectif, mais elle ne doit jamais remplacer la réflexion critique des chercheurs.

Nous pensons que cette méthode peut rendre les sciences humaines plus précises. Elle permet d’aborder des sujets sensibles avec des bases solides, en s’appuyant sur des données et des faits plutôt que sur des impressions ou des émotions.

# Enjeux environnementaux : 
L’essor des grands modèles de langage a transformé les usages du NLP, mais il a aussi introduit une consommation énergétique préoccupante. L’entraînement de GPT-3, par exemple, a nécessité 355 années-GPU et aurait généré environ 552 tonnes de CO₂ (équivalent à plus de 120 allers-retours Paris–New York en avion) selon des estimations compilées par Patterson et al. (2021) et corroborées par OpenAI. D’autres travaux, comme ceux de Strubell et al. (2019), ont souligné que le simple fine-tuning de BERT sur une tâche comme le question answering pouvait générer l’équivalent de 1,5 tonne de CO₂ — soit les émissions annuelles d’un Français moyen pour le chauffage résidentiel.
Face à ces constats, notre projet — à l’image de la démarche de nos encadrants — assume une position de sobriété technologique. Nous faisons le choix de ne pas utiliser les grands modèles de type GPT (comme GPT-3, LLaMA ou PaLM), non par contrainte technique, mais par cohérence environnementale. Ce choix est fondé sur un principe : l’analyse thématique de textes en sciences sociales peut être rigoureuse sans être énergivore.
Nous utilisons à la place des modèles compacts mais performants comme MiniLM (33 millions de paramètres) ou GTR-T5 (~335 millions), qui permettent de générer des embeddings sémantiques de qualité avec un impact énergétique réduit d’un facteur 10 à 100 par rapport aux très grands modèles. Ces choix ne sacrifient ni la précision des regroupements, ni la finesse de l’analyse linguistique.
En complément, nous avons intégré plusieurs pratiques pour réduire l’empreinte computationnelle globale :
Mise en cache systématique des embeddings pour éviter les recalculs à chaque exécution ;
Réduction de dimension précoce (via PCA ou UMAP), limitant le poids des opérations ultérieures ;
Utilisation de clustering local sur des vecteurs réduits, évitant les algorithmes coûteux en O(n²) ;
Désactivation des inférences redondantes sur GPU ou cloud, en privilégiant le calcul local optimisé.
Ces décisions s’inscrivent dans une vision d’une intelligence artificielle responsable, capable de produire des résultats utiles dans des contextes sociaux sensibles, sans aggraver la pression écologique liée à l’extraction de données et à l’entraînement de modèles surdimensionnés.
En définitive, notre projet démontre qu’un traitement automatique des textes rigoureux, reproductible et utile peut être réalisé sans dépendre des modèles les plus énergivores du marché, en cohérence avec les principes d’une ingénierie sobre, éthique et durable.

## Références :
[Strubell, E., Ganesh, A., & McCallum, A. (2019). Energy and Policy Considerations for Deep Learning in NLP. arXiv:1906.02243]
 (https://arxiv.org/abs/1906.02243)
[Patterson, D. et al. (2021). Carbon Emissions and Large Neural Network Training. Google Research]
(https://arxiv.org/abs/2104.10350)
[OpenAI (2020). GPT-3 Model Card.](https://beta.openai.com/docs/model-index-for-researchers)



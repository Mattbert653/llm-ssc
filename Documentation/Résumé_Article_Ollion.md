

## Introduction
grande augmentation du volume de données textuelle pose un problème pour l'annotation (à la main est coûteuse et l'automatique manque parfois de finnesse) --> trouver un compromis.

## Méthodes
 - annotation manuelle
 - machine learning
    - Latent Dirichlet Allocation (LDA), une technique non supervisée très utilisée depuis les années 2000 pour détecter les sujets dans de vastes ensembles de documents.
    - L'apprentissage supervisé : entraîner un algorithme sur un échantillon annoté, puis à l’utiliser pour classifier un ensemble plus vaste

Il existe toujours un écart entre les deux façons d'annoter du texte
Les LLM semblent pouvoir combler cet écart : fondé sur une architecture en réseau de neuronnes, les LLM peuvent des séquences de texte pour une large gamme de tâches.

## Experiences
**Journalisme politique** : étude des articles du Monde
- L’étude se concentre sur l’évolution de la couverture politique dans les médias, notamment la montée du journalisme de course de chevaux (horse-race journalism), où la politique est décrite en termes stratégiques plutôt qu'en termes de contenu des politiques publiques.
- L’étude se concentre sur l’évolution de la couverture politique dans les médias, notamment la montée du journalisme de course de chevaux (horse-race journalism), où la politique est décrite en termes stratégiques plutôt qu'en termes de contenu des politiques publiques.
- Les indicateurs : 
    - Task 1 - "Policy vs. Politics" : Identification des phrases qui décrivent des mesures politiques concrètes (policy) vs. celles qui se concentrent sur les stratégies et les jeux de pouvoir (politics).
    - Task 2 - "Off-the-record" : Détection des citations anonymes révélant des informations en coulisses.
- Méthodologie :
    - 3 types d'annotateurs :
        - Scientifique social expert (expérimenté, peu de temps pour annoter)
        - Assistants de recherche (compétents mais moins spécialisés)
        - Micro-travailleurs (peu formés)
Chaque groupe a annoté un ensemble d’articles pour entraîner un modèle d’apprentissage automatique qui sera ensuite évalué sur un ensemble test.
- Objectifs de l'expérience :
    - Vérifier si un modèle supervisé entraîné par un expert peut atteindre une précision équivalente ou supérieure à celle des humains.
    - Évaluer l’impact du niveau d’expertise des annotateurs sur la qualité des modèles entraînés.
 <!-- ![Résultats](Résumé_exp1.png)-->
 

# Planning Artishow


```mermaid
gantt
    title Planning Artishow
    dateFormat  YYYY-MM-DD
    axisFormat  %d-%m

    section Recherche et cadrage
    Recherche bibliographique topic modeling / Documentation (groupe)     : active, 2025-02-20, 2025-04-30
    Comparaison méthode et critère (M & J)            :  2025-02-25, 2025-04-05

    section Expérimentation et choix
    Construction corpus text (M & X)        : crit, 2025-03-03, 2025-04-02
    Expérimentation méthodes  (T & J)      :  2025-03-03, 2025-04-02
    Comparaison et choix final  (Groupe)    : active,2025-04-01, 2025-04-30

    section Implémentation
    Prétraitement des textes  (X)      : crit, 2025-04-13, 2025-05-25
    Implémentation algorithme    (T)   :  2025-04-13, 2025-06-01
    Optimisation et tests     (J)      : crit, 2025-04-13, 2025-06-05
    Documentation technique     (M)    :  2025-04-13, 2025-06-05

    section Design et intégration
    Maquettage interface     (M & T)       : crit, 2025-05-10, 2025-05-17
    Intégration dans l'application (J & X)  : 2025-05-17, 2025-06-03

    section Test et mise en production
    Tests avec utilisateurs    (Groupe)     : active, 2025-05-25, 2025-06-15
    Ajustements finaux      (Groupe)        : active, 2025-06-05, 2025-06-17
    Déploiement et documentation (Groupe)   : active, 2025-06-17, 2025-06-26

    section Contraintes/Réunions
    Vacances : active, 2025-02-22, 2025-03-02 
    Vacances : active, 2025-04-19, 2025-04-26
    Partiels : active, 2025-04-19, 2025-04-30
    Réunion 1 : milestone, 2025-04-01, 2025-04-02
    Rétrospection Planning : milestone, 2025-04-01, 2025-04-02
    Réunion 2 : milestone, 2025-04-29, 2025-04-30
    Rétrospection Planning : milestone, 2025-05-17, 2025-05-18
    Évaluation intermédiaire : milestone, 2025-04-30, 2025-05-01
    Revues Finales  : milestone, 2025-06-25, 2025-06-27
```

# Tableau récapitulatif
| Phase                          | Tâche                                                                                                               | Personnes concernées                                                                                                                                                                      | Début      | Fin        |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ---------- |
| **Recherche et cadrage**       | Recherche bibliographique topic modeling (LDA, NMF, clustering...) / Documentation : Travail qui sera en réalité continu tout au long du projet (Cadence différentes selon l'avancement) | Groupe     | 2025-02-20 | 2025-04-30 |
|                                | Comparaison méthode et critère : Chercher la méthode la plus efficace (Càd précision, vitesse, interprétabilité...) | Matthieu & Jules                                                                                                                                                                          | 2025-02-25 | 2025-04-05 |
| **Expérimentation et choix**   | Construction corpus text (Variés et annotés)                                                                        | Matthieu & Xisco                                                                                                                                                                          | 2025-03-03 | 2025-04-02 |
|                                | Expérimentation méthodes (Afin de trouver la plus robuste)                                                          | Théo & Jules                                                                                                                                                                             | 2025-03-03 | 2025-04-02 |
|                                | Comparaison et choix final (La plus robuste)                                                                        | Groupe                                                                                                                                                                                    | 2025-04-01 | 2025-04-30 |
| **Implémentation**             | Prétraitement des textes                                                                                            | Xisco (mais les autres auront un regard sur le travail)                                                                                                                           | 2025-04-13 | 2025-05-25 |
|                                | Implémentation algorithme                                                                                          | Théo (mais les autres auront un regard sur le travail)                                                                                                                            | 2025-04-13 | 2025-06-01 |
|                                | Optimisation et tests                                                                                               | Jules (mais les autres auront un regard sur le travail)                                                                                                                           | 2025-04-13 | 2025-06-05 |
|                                | Documentation technique                                                                                             | Matthieu  (mais les autres avoir un regard sur le travail)                                                                                                                       | 2025-04-13 | 2025-06-05 |
| **Design et intégration**      | Maquettage interface (Ergonomie...)                                                                                 | Matthieu & Théo                                                                                                                                                                           | 2025-05-10 | 2025-05-17 |
|                                | Intégration dans l'application                                                                                      | Jules & Xisco                                                                                                                                                                             | 2025-05-17 | 2025-06-03 |
| **Test et mise en production** | Tests avec utilisateurs                                                                                             | Groupe                                                                                                                                                                                    | 2025-05-25 | 2025-06-15 |
|                                | Ajustements finaux                                                                                                  | Groupe                                                                                                                                                                                    | 2025-06-05 | 2025-06-17 |
|                                | Déploiement et documentation                                                                                        | Groupe                                                                                                                                                                                    | 2025-06-17 | 2025-06-26 |
| **Contraintes/Réunions**       | Vacances                                                                                                            | -                                                                                                                                                                                         | 2025-02-22 | 2025-03-02 |
|                                | Vacances                                                                                                            | -                                                                                                                                                                                         | 2025-04-19 | 2025-04-26 |
|                                | Réunion 1 - Avant le choix de la méthode                                                                            | -                                                                                                                                                                                         | 2025-04-01 | 2025-04-02 |
|                                | Rétrospective Planning - Permettra de gérer les retards éventuels, adapter le planning                               | -                                                                                                                                                                                         | 2025-04-01 | 2025-04-02 |
|                                | Réunion 2 - Après le choix de la méthode                                                                            | -                                                                                                                                                                                         | 2025-04-29 | 2025-04-30 |
|                                | Partiels                                                                                                            | -                                                                                                                                                                                         | 2025-04-19 | 2025-04-30 |
|                                | Rétrospective Planning - Idem                                                                                       | -                                                                                                                                                                                         | 2025-05-17 | 2025-05-18 |
|                                | Évaluation intermédiaire - Rendu d'un Jupiter                                                                       | -                                                                                                                                                                                         | 2025-04-30 | 2025-05-01 |
|                                | Revues Finales - méthode implémentée                                                                                | -                                                                                                                                                                                         | 2025-06-25 | 2025-06-27 |

# NB
- Les tâches sont attroibuées à des groupes ou à des personnes, mais évidemment chacun pourra avoir un impact sur le code de chacun. Il ne faut pas oublier que c'est un travail colaboratif, personne n'est seul à travailler sur un code, d'où l'utilité d'avoir un gitLab.
- Le planning n'est évidemment pas fixe, des sessions de rétrospection ont été prévu afin de pouvoir le modifier si retard il y a.

# Planning Artishow

## Diagramme Gantt

```mermaid
gantt
    title Planning Artishow
    dateFormat  YYYY-MM-DD
    axisFormat  %d-%m
    todayMarker stroke-width:2px,stroke:red,opacity:0.5

    section Recherche et cadrage
    Recherche bibliographique topic modeling (X & T)     : crit, 2024-02-20, 2024-03-10
    Comparaison méthode et critère (M & J)            :  2024-02-25, 2024-03-12

    section Expérimentation et choix
    Construction corpus text (M & X)        : crit, 2024-03-12, 2024-04-01
    Expérimentation méthodes  (T & J)      :  2024-03-12, 2024-04-01
    Comparaison et choix final  (Groupe)    : active,2024-04-01, 2024-04-10

    section Implémentation
    Prétraitement des textes  (X)      : crit, 2024-04-15, 2024-04-25
    Implémentation algorithme    (T)   : crit, 2024-04-20, 2024-05-05
    Optimisation et tests     (J)      : crit, 2024-04-25, 2024-05-10
    Documentation technique     (M)    : crit, 2024-04-15, 2024-05-10

    section Design et intégration
    Maquettage interface     (M & T)       : crit, 2024-05-05, 2024-05-15
    Intégration dans l'application (J & X)  : 2024-05-10, 2024-05-25

    section Test et mise en production
    Tests avec utilisateurs    (Groupe)     : active, 2024-05-25, 2024-06-05
    Ajustements finaux      (Groupe)        : active, 2024-06-05, 2024-06-15
    Déploiement et documentation (Groupe)   : active, 2024-06-10, 2024-06-20
    Revues Finales  : milestone, 2024-06-15, 2024-06-20
```

## Tableau récapitulatif des étapes

| **Phase**                      | **Tâche**                                          | **Dates**                | **Personnes responsables**            |
|---------------------------------|---------------------------------------------------|--------------------------|---------------------------------------|
| **Recherche et cadrage**        | Recherche bibliographique topic modeling          | 2024-02-20 → 2024-03-10  | X & T                                 |
|                                 | Comparaison méthode et critère                    | 2024-02-25 → 2024-03-12  | M & J                                 |
| **Expérimentation et choix**    | Construction corpus text                          | 2024-03-12 → 2024-04-01  | M & X                                 |
|                                 | Expérimentation méthodes                          | 2024-03-12 → 2024-04-01  | T & J                                 |
|                                 | Comparaison et choix final                        | 2024-04-01 → 2024-04-10  | Groupe                                |
| **Implémentation**              | Prétraitement des textes                          | 2024-04-15 → 2024-04-25  | X                                     |
|                                 | Implémentation algorithme                         | 2024-04-20 → 2024-05-05  | T                                     |
|                                 | Optimisation et tests                             | 2024-04-25 → 2024-05-10  | J                                     |
|                                 | Documentation technique                           | 2024-04-15 → 2024-05-10  | M                                     |
| **Design et intégration**       | Maquettage interface                              | 2024-05-05 → 2024-05-15  | M & T                                 |
|                                 | Intégration dans l'application                    | 2024-05-10 → 2024-05-25  | J & X                                 |
| **Test et mise en production**  | Tests avec utilisateurs                           | 2024-05-25 → 2024-06-05  | Groupe                                |
|                                 | Ajustements finaux                                | 2024-06-05 → 2024-06-15  | Groupe                                |
|                                 | Déploiement et documentation                      | 2024-06-10 → 2024-06-20  | Groupe                                |
|                                 | Revues Finales                                    | 2024-06-15 → 2024-06-20  | Groupe                                |

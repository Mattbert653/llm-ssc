```mermaid
gantt
    title Planning Artishow
    dateFormat  YYYY-MM-DD
    axisFormat  %d-%m
    todayMarker stroke-width:2px,stroke:red,opacity:0.5

    section Phase 1 : Recherche et cadrage
    Recherche bibliographique topic modeling (X & T)     : crit,A1, 2024-02-20, 2024-03-10
    Comparaison méthode et critère (M & J)            : C1, 2024-02-25, 2024-03-12

    section Phase 2 : Expérimentation et choix
    Construction corpus text (M & X)        : crit, AC2, 2024-03-12, 2024-04-01
    Expérimentation méthodes  (T & J)      : BD2, 2024-03-12, 2024-04-01
    Comparaison et choix final  (Groupe)    : active, ALL2, 2024-04-01, 2024-04-10

    section Phase 3 : Implémentation
    Prétraitement des textes  (X)      : crit, A3, 2024-04-15, 2024-04-25
    Implémentation algorithme    (T)   : crit, B3, 2024-04-20, 2024-05-05
    Optimisation et tests     (J)      : crit, C3, 2024-04-25, 2024-05-10
    Documentation technique     (M)    : crit, D3, 2024-04-15, 2024-05-10

    section Phase 4 : Design et intégration
    Maquettage interface     (M & T)       : crit, AC4, 2024-05-05, 2024-05-15
    Intégration dans l'application (J & X)  : BD4, 2024-05-10, 2024-05-25

    section Phase 5 : Test et mise en production
    Tests avec utilisateurs    (Groupe)     : active,AB5, 2024-05-25, 2024-06-05
    Ajustements finaux      (Groupe)        : active, CD5, 2024-06-05, 2024-06-15
    Déploiement et documentation (Groupe)   : active, ALL5, 2024-06-10, 2024-06-20
    Revues Finales  : milestone, ALL6, 2024-06-15, 2024-06-20

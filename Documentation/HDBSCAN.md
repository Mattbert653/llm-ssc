## 2.3.8. HDBSCAN

**HDBSCAN** (Hierarchical Density-Based Spatial Clustering of Applications with Noise) est une extension de l'algorithme DBSCAN qui permet de détecter des clusters de formes et de densités variées dans les données. Contrairement à DBSCAN, HDBSCAN peut identifier des clusters avec des densités différentes sans avoir à spécifier un paramètre de densité global.

### 2.3.8.1. Principe de fonctionnement

HDBSCAN fonctionne en construisant une hiérarchie de clusters basée sur la densité des points. Les étapes principales sont :

1. **Construction du graphe des k-plus proches voisins** : Pour chaque point, on identifie ses k-plus proches voisins afin de capturer la structure locale des données.
```latex 
2. **Calcul de la distance mutualisée** : La distance mutualisée entre deux points \( x_i \) et \( x_j \) est définie comme :

   \[
   \text{dist}\_{\text{mutualisée}}(x_i, x_j) = \max(\text{core}(x_i), \text{core}(x_j), \text{dist}(x_i, x_j))
   \]

   où \( \text{core}(x) \) est la distance au k-ème plus proche voisin de \( x \), et \( \text{dist}(x_i, x_j) \) est la distance euclidienne entre \( x_i \) et \( x_j \).
```
3. **Construction de l'arbre de cluster** : En utilisant les distances mutualisées, un arbre de cluster est construit en fusionnant les points et les clusters basés sur la densité.

4. **Extraction des clusters stables** : Les clusters stables sont extraits de l'arbre en identifiant les régions avec une densité persistante.

### 2.3.8.2. Avantages de HDBSCAN

- **Détection de clusters de densités variées** : Contrairement à DBSCAN, HDBSCAN peut identifier des clusters avec des densités différentes sans avoir à spécifier un paramètre de densité global.

- **Robustesse au bruit** : HDBSCAN est capable d'identifier les points bruités (outliers) de manière efficace, ce qui améliore la qualité des clusters détectés.

- **Hiérarchie de clusters** : L'algorithme fournit une hiérarchie de clusters qui peut être utilisée pour explorer les structures des données à différentes échelles.

Pour plus de détails et des exemples d'utilisation, veuillez consulter la [documentation officielle de scikit-learn](https://scikit-learn.org/stable/modules/clustering.html#hdbscan).

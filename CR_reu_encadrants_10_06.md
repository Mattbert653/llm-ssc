# Compte rendu – Réunion encadrants Artishow

## Date  
Semaine précédant la semaine Artishow (préparation finale)

---

## Sujets abordés

### 🔧 Ajustements techniques

- **Stopwords**
  - Ajouter une option de sélection de la langue (français, anglais…) pour le nettoyage automatique des stopwords.
  - Revoir l’ordre des étapes dans le _clean text_ : d’abord les opérations lourdes de nettoyage (minuscule, ponctuation, accents), puis les stopwords.

- **Données à traiter**
  - Ajouter plus de texte dans les corpus pour améliorer la qualité des clusters.
  - Compléter les sections du rapport contenant des points d’interrogation par des détails techniques précis (ex : taille des vecteurs, nombre de topics, paramètres de Bertopic…).

- **Clustering**
  - Bien expliciter comment les clusters sont sélectionnés : en fonction de la densité sémantique et des mots-clés représentatifs.
  - Insister sur la **vulgarisation** : rendre compréhensible chaque étape du traitement, même pour un public non expert.

---

### 📊 Données et Environnement

- **Anomalies repérées**
  - Corriger les valeurs incohérentes (ex : passage de 52 à 552 tonnes de CO₂).
  - Clarifier les chiffres : 355 années GPU ≠ réaliste → préciser les hypothèses ou erreurs d’échelle.

- **Impact carbone**
  - Entraînement Bertopic + fine-tuning ≈ 1,5 tonne de CO₂.
  - Mentionner la **frugalité** de notre propre application en comparaison (calculs locaux, modèles préentraînés, déploiement léger).

---

### 🧠 Enjeux sociaux et éthiques

- **Objectivité**
  - Éviter de parler de “vérité” ou d’objectivité forte.
  - Souligner plutôt la **formalisation** et la **réplicabilité** : même données en entrée ≠ toujours même résultat (modèle non déterministe).
  - La notion d’objectivité est à double tranchant : rester humble, expliquer les biais possibles.

- **Corpus et utilisateurs**
  - Refuser l’intégration directe de PDF → trop coûteux, le “prix d’entrée” de l’outil reste la **constitution d’un corpus textuel** par l’utilisateur.
  - Toujours penser à un **public cible** : définir un persona (ex : *Lucie, analyste musical dans la chanson française* ou *Paul, analyste en finance durable*).
  - Donner un exemple de corpus-type **qui parle au lecteur**.

---

### 🛠️ Déploiement et interface

- **Poster**
  - À finaliser ce **week-end**, envoi prévu **lundi matin**.
  - Mettre en valeur l’aspect **frugal**, reproductible et accessible de l'application.
  - Présenter l’interface Streamlit de façon engageante : **“paillettes et contexte”**, guider l’utilisateur pas à pas.

- **Langues**
  - Interface bilingue : **français / anglais** pour élargir l’audience.
  - Justifier les choix de design et de fonctionnalité dans le poster et la démo.

- **Semaine Artishow**
  - **Déploiement prévu lundi matin**, juste avant le début de la semaine de présentation.

---

## ✅ Points d’action

- [ ] Intégrer la sélection de langue pour les stopwords.
- [ ] Réorganiser le pipeline de nettoyage de texte.
- [ ] Compléter les zones techniques manquantes du rapport.
- [ ] Ajouter des exemples concrets de corpus et d’utilisateurs types.
- [ ] Corriger les données erronées dans les estimations CO₂.
- [ ] Finaliser le poster en insistant sur les points clés : reproductibilité, frugalité, accessibilité.
- [ ] Préparer la démonstration Streamlit avec guidage clair et justification des choix.

---

## 📌 Remarque finale
Supprimer la dernière phrase du rapport qui commence par : *“le modèle de langue est construit sur des données…”* → formulation trop vague et risquée.

import streamlit as st
import os
import pandas as pd
from tempfile import NamedTemporaryFile
from Clustering_BERTopic import pipeline_bertopic

st.set_page_config(
    page_title="Artishow - Analyse Sémantique",
    layout="wide"
)




st.title(" ARTISHOW - LLM SSC")
st.markdown("""
**Objectif de l'application**  
Artishow vous permet d'analyser un corpus de textes (comme des paroles de chansons, des avis, ou des extraits d’articles) en identifiant automatiquement les **thèmes principaux** grâce à des modèles de langage avancés.

**Étapes à suivre**  
1. Importez un fichier `.csv` contenant vos textes (une ligne = un document).  
2. Sélectionnez la colonne contenant les textes à analyser.  
3. Choisissez la langue, le modèle d’analyse et la méthode de regroupement (clustering).  
4. Lancez l’analyse pour explorer les **groupes de thèmes détectés** via une visualisation interactive et des résumés clairs.

Les résultats incluent des fichiers CSV exportables, une visualisation interactive des clusters et un résumé des mots-clés thématiques.
""")

uploaded_file = st.file_uploader("📄 Importer un fichier CSV", type="csv")

if uploaded_file is not None:
    try:
        df_preview = pd.read_csv(uploaded_file)
        st.write("Aperçu des données :", df_preview.head())
        langue = st.selectbox("🌐 Langue du texte", ["french", "english"], help="Sélectionnez la langue des textes pour une meilleure analyse.")

        text_column = st.selectbox("📝 Choisir la colonne de texte", df_preview.columns)

        embedding_model = st.selectbox(" Modèle de plongement sémantique", [
            "all-MiniLM-L6-v2",
        ], help="Modèles de Sentence Transformers. MiniLM est rapide.")

        reudction_dim = st.selectbox("🔍 Méthode de Réduction de dimension", [ "umap", "pca"])
        st.markdown("""Il est recommandé d'utiliser **UMAP**, qui est plus adapté pour les données textuelles et permet une meilleure séparation des clusters. **PCA** peut être utilisé pour des données plus simples ou lorsque la vitesse est prioritaire.""")
        clustering_method = st.selectbox("🧠 Méthode de clustering", [
            "hdbscan - automatique, bon pour des structures complexes",
            "kmeans - précis mais nécessite de choisir le nombre de clusters"
            
        ])
        st.markdown("""**HDBSCAN** est recommandé pour des données textuelles, car il s'adapte automatiquement à la structure des données. **KMeans** est plus rapide mais nécessite de spécifier le nombre de clusters à l'avance.""")
        clustering_method = "kmeans" if "kmeans" in clustering_method else "hdbscan"

        if reudction_dim == "pca":
            n_components_pca = st.slider(
                " Réduction de dimension (PCA) - Précision vs généralisation",
                min_value=2,
                max_value=20,
                value=5,
                help="2-3 : pour visualisation. 5-10 : bon pour clustering. >10 : plus de finesse mais plus de bruit."
            )
        else:
            n_components_pca = st.slider(
                " Réduction de dimension (UMAP) - Précision vs généralisation",
                min_value=2,
                max_value=20,
                value=5,
                help="2-3 : pour visualisation. 5-10 : bon pour clustering. >10 : plus de finesse mais plus de bruit."
            )
        if clustering_method == "kmeans":
            n_clusters = st.slider(" Nombre de clusters", 2, 20, 5)
            min_cluster_size = 0
        else:
            n_clusters = 0
            min_cluster_size = st.slider(" Taille minimale des clusters (HDBSCAN)", 5, 100, 20)

        show_plot = st.checkbox("📈 Afficher la visualisation interactive", value=True)
        save = st.checkbox("💾 Enregistrer le corpus regroupé par cluster", value=True, help="Téléchargez un fichier CSV avec les textes regroupés par cluster.")

        if st.button("🚀 Lancer l'analyse"):
            with NamedTemporaryFile(delete=False, suffix=".csv", mode="wb") as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                csv_path = tmp_file.name

            st.info("Analyse en cours...")

            topic_model, topics, probs, fig, df_clusters = pipeline_bertopic(
                csv_path=csv_path,
                embedding_model_str=embedding_model,
                clustering_method=clustering_method,
                n_clusters=n_clusters,
                min_cluster_size=min_cluster_size,
                text_column=text_column,
                show_plot=show_plot,
                n_components_pca=n_components_pca, 
                langue= langue,
                reudction_dim= reudction_dim, 
                save=save
            )

            st.success("Analyse terminée 🎉")
            st.write("📚 Résumé des topics détectés :")
            st.dataframe(topic_model.get_topic_info())

            if fig:
                st.plotly_chart(fig, use_container_width=True)
                st.write("Vous pouvez zoomer et explorer les clusters interactifs ci-dessous (double clic pour revenir au zoom de base):")
            if save:
                csv_bytes = df_clusters.to_csv(index=False).encode("utf-8")
                st.markdown("### 📁 Télécharger le fichier CSV complet trié par cluster")
                st.download_button(
                    label="⬇️ Télécharger le corpus regroupé par cluster",
                    data=csv_bytes,
                    file_name="corpus_clusters.csv",
                    mime="text/csv"
    )

    except Exception as e:
        st.error(f"❌ Erreur lors du traitement du fichier : {e}")
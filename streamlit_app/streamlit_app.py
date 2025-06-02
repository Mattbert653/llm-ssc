import streamlit as st
import os
import pandas as pd
from tempfile import NamedTemporaryFile
from Clustering_BERTopic import pipeline_bertopic

st.set_page_config(
    page_title="Analyse de clusters BERTopic",
    layout="wide"
)

st.title("🔍 Analyse de Thèmes avec BERTopic")
st.markdown("Charge un fichier CSV, choisis les paramètres d'analyse, et explore les **thèmes identifiés automatiquement**.")

uploaded_file = st.file_uploader("📄 Importer un fichier CSV", type="csv")

if uploaded_file is not None:
    try:
        # Lecture directe pour prévisualisation
        df_preview = pd.read_csv(uploaded_file)
        st.write("Aperçu des données :", df_preview.head())

        # Sélection colonne de texte
        text_column = st.selectbox("📝 Choisir la colonne de texte", df_preview.columns)

        # Paramètres du modèle
        embedding_model = st.selectbox("🤖 Modèle de plongement sémantique", [
            "all-MiniLM-L6-v2",
            "all-mpnet-base-v2",
            "paraphrase-MiniLM-L3-v2"
        ])
        clustering_method = st.selectbox("🧠 Méthode de clustering", ["kmeans", "hdbscan"])

        col1, col2 = st.columns(2)
        with col1:
            n_components_pca = st.slider("🔢 Composantes PCA", 2, 20, 5)
        with col2:
            if clustering_method == "kmeans":
                n_clusters = st.slider("📊 Nombre de clusters", 2, 20, 5)
                min_cluster_size = 0
            else:
                n_clusters = 0
                min_cluster_size = st.slider("📉 Min cluster size (HDBSCAN)", 5, 100, 20)

        show_plot = st.checkbox("📈 Afficher la visualisation interactive", value=True)
        save = st.checkbox("💾 Sauvegarder les résultats en CSV", value=True)

        if st.button("🚀 Lancer l'analyse"):
            with NamedTemporaryFile(delete=False, suffix=".csv", mode="wb") as tmp_file:
                tmp_file.write(uploaded_file.getbuffer())
                csv_path = tmp_file.name

            st.info("Analyse en cours...")

            topic_model, topics, probs, fig = pipeline_bertopic(
                csv_path=csv_path,
                embedding_model_str=embedding_model,
                clustering_method=clustering_method,
                n_clusters=n_clusters,
                min_cluster_size=min_cluster_size,
                text_column=text_column,
                show_plot=show_plot,
                save=save,
                n_components_pca=n_components_pca
            )
            st.plotly_chart(fig, use_container_width=True)

            st.success("Analyse terminée 🎉")
            st.write("📚 Résumé des topics détectés :")
            st.dataframe(topic_model.get_topic_info())

    except Exception as e:
        st.error(f"❌ Erreur lors du traitement du fichier : {e}")
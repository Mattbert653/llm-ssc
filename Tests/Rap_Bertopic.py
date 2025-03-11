import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from bertopic import BERTopic
from umap import UMAP
import spacy


df = pd.read_csv("/Users/theopalagi/Documents/Telecom/Artishow/llm-ssc/Corpus-texte/Rap.csv")


documents = df["text"].dropna().tolist()


nlp = spacy.load("en_core_web_sm")

def lemmatize(text):
    doc = nlp(text)
    return " ".join([token.lemma_ for token in doc if not token.is_stop and not token.is_punct])

documents_cleaned = [lemmatize(doc) for doc in documents]


vectorizer = TfidfVectorizer(stop_words='english')
X = vectorizer.fit_transform(documents_cleaned)

X_dense = X.toarray()


umap_model = UMAP(n_components=1, n_neighbors=5, min_dist=0.1, metric='cosine')
topic_model = BERTopic(umap_model=umap_model)

topics, probabilities = topic_model.fit_transform(documents_cleaned)


print(topic_model.get_topic_info())


topic_model.visualize_topics()

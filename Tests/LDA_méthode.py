import pandas as pd
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer

df= pd.read_csv("Corpus-texte/rap_avec_tokens.csv")
documents = df["text"].dropna().tolist()
stop_words_fr = ["le", "la", "les", "est", "un", "en", "et"]
vectorizer = CountVectorizer(stop_words=stop_words_fr)
X = vectorizer.fit_transform(documents)

lda = LatentDirichletAllocation(n_components=2, random_state=42)
lda.fit(X)

for index, topic in enumerate(lda.components_):
    print(f"Topic {index}:")
    print([vectorizer.get_feature_names_out()[i] for i in topic.argsort()[-10:]])

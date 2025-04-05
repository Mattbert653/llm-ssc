import pandas as pd
from transformers import AutoTokenizer


tokenizer = AutoTokenizer.from_pretrained("bert-base-uncased")
df = pd.read_csv("/Users/theopalagi/Documents/Telecom/Artishow/llm-ssc/Corpus-texte/Rap.csv" ) # Remplace par le bon chemin
#permet de tokeniser chaque texte et compter le nombre de token
df["nombre_tokens"] = df["text"].astype(str).apply(lambda x: len(tokenizer.tokenize(x)))

print(df[["text", "nombre_tokens"]].head())

df.to_csv("fichier_avec_tokens.csv", index=False)

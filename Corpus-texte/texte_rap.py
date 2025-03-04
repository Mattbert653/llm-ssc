import pandas as pd
df = pd.read_parquet("hf://datasets/nateraw/rap-lyrics-v2/data/train-00000-of-00001-0d87a5bc980f4999.parquet")
# pour sauvegarder en local
df.to_csv("2025-03-04-nateraw_rap_lyrics.csv")
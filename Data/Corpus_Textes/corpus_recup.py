from datasets import load_dataset
import pandas as pd

dataset = load_dataset("mrm8488/fake-news")
df = pd.DataFrame(dataset['train'].select(range(5000))) # Limiter à 5000 lignes pour la démonstration
df.to_csv("fake_news1.csv", index=False)
import subprocess
import csv

# Requête : tu peux la changer à volonté
query = '"éducation OR université OR étudiant lang:fr"'
max_tweets = 500

# Commande snscrape
command = f"snscrape --max-results {max_tweets} --jsonl twitter-search '{query}'"

# Lancer la commande et capturer la sortie
result = subprocess.run(command, shell=True, capture_output=True, text=True)

# Parser la sortie JSONL
tweets = []
for line in result.stdout.splitlines():
    try:
        import json
        tweet = json.loads(line)
        tweets.append(tweet["content"])
    except json.JSONDecodeError:
        continue

# Sauvegarder dans un CSV
with open("tweets.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["tweet"])
    for t in tweets:
        writer.writerow([t])

print(f"{len(tweets)} tweets récupérés et sauvegardés dans tweets.csv ✅")

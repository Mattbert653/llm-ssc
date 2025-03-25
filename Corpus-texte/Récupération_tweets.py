import tweepy
import csv

# 🔑 Ta Bearer Token
BEARER_TOKEN = "AAAAAAAAAAAAAAAAAAAAAAV3zwEAAAAAwBTlJHwmGaKyrZcZWEFkKSGA4k0%3DLNvDfUJGi1iOuA5v6qqng0asJcCehU25Q9sQJ5y54ywfAhowy3"

# 🔍 Requête de recherche (simple et efficace pour test)
query = "macron lang:fr"
max_results = 100      # max = 100 par requête
total_limit = 100      # change à 500+ quand ça marche

# ✅ Connexion à l'API
client = tweepy.Client(bearer_token=BEARER_TOKEN, wait_on_rate_limit=True)

# 📥 Liste pour stocker les tweets
tweets = []

print("📡 Récupération des tweets en cours...\n")

# 🔁 Récupération avec boucle + affichage
for tweet in tweepy.Paginator(
    client.search_recent_tweets,
    query=query,
    tweet_fields=["created_at", "lang", "public_metrics", "author_id"],
    max_results=max_results
).flatten(limit=total_limit):

    if tweet.lang == "fr":
        print(f"[{tweet.created_at}] @{tweet.author_id} : {tweet.text[:80]}...")

        tweets.append([
            tweet.id,
            tweet.created_at,
            tweet.author_id,
            tweet.text.replace("\n", " "),
            tweet.public_metrics.get("like_count", 0),
            tweet.public_metrics.get("retweet_count", 0)
        ])

# ✅ Écriture dans un CSV
if tweets:
    with open("tweets.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["id", "date", "author_id", "text", "likes", "retweets"])
        writer.writerows(tweets)
    print(f"\n✅ {len(tweets)} tweets enregistrés dans tweets.csv")
else:
    print("\n⚠️ Aucun tweet récupéré ! Vérifie : quota, requête, token.")

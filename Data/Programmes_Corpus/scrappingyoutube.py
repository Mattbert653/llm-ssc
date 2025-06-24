from googleapiclient.discovery import build
import csv
import re

API_KEY = 'AIzaSyDldwJ245djLnNXIgQpDF43kEb4HSC54Hk'  # Replace with your actual API key
VIDEO_ID = 'D14qZFAzctI'  # Replace with your video ID
MAX_RESULTS = 100

# Emoji removal function using regex
def remove_emojis(text):
    emoji_pattern = re.compile(
        "["u"\U0001F600-\U0001F64F"  # emoticons
        u"\U0001F300-\U0001F5FF"  # symbols & pictographs
        u"\U0001F680-\U0001F6FF"  # transport & map symbols
        u"\U0001F1E0-\U0001F1FF"  # flags (iOS)
        u"\U00002700-\U000027BF"  # Dingbats
        u"\U000024C2-\U0001F251"  # Enclosed characters
        "]+", flags=re.UNICODE)
    return emoji_pattern.sub(r'', text)

youtube = build('youtube', 'v3', developerKey=API_KEY)

comments = []

def get_comments(video_id):
    next_page_token = None
    comment_id = 1

    while True:
        response = youtube.commentThreads().list(
            part='snippet',
            videoId=video_id,
            maxResults=MAX_RESULTS,
            textFormat='plainText',
            pageToken=next_page_token
        ).execute()

        for item in response['items']:
            raw_comment = item['snippet']['topLevelComment']['snippet']['textDisplay']
            clean_comment = remove_emojis(raw_comment).strip()
            comments.append([comment_id, clean_comment])
            comment_id += 1

        next_page_token = response.get('nextPageToken')
        if not next_page_token:
            break

    print(f"{len(comments)} comments fetched.")

def save_to_csv(filename):
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['id', 'text'])  # Header
        writer.writerows(comments)
    print(f"Comments saved to {filename}")

get_comments(VIDEO_ID)
save_to_csv('youtube_comments.csv')
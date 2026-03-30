import requests
import time
import os

TELEGRAM_TOKEN = os.getenv("TELEGRAM_TOKEN")
YOUTUBE_API_KEY = os.getenv("YOUTUBE_API_KEY")

def youtube_ara(query):
    url = f"https://www.googleapis.com/youtube/v3/search?part=snippet&q={query}&key={YOUTUBE_API_KEY}&type=video&maxResults=1"
    data = requests.get(url).json()
    
    try:
        video_id = data["items"][0]["id"]["videoId"]
        return f"https://www.youtube.com/watch?v={video_id}"
    except:
        return "Video bulunamadı"

def ai_yorumla(text):
    if "korku" in text:
        return "korku videoları"
    elif "komik" in text:
        return "komik videolar"
    elif "müzik" in text:
        return "pop müzik"
    else:
        return text

def mesaj_gonder(chat_id, text):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"
    requests.post(url, data={"chat_id": chat_id, "text": text})

def bot_calistir():
    last_update = 0
    
    while True:
        url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/getUpdates?offset={last_update}"
        response = requests.get(url).json()
        
        for update in response.get("result", []):
            last_update = update["update_id"] + 1
            
            try:
                mesaj = update["message"]["text"]
                chat_id = update["message"]["chat"]["id"]
                
                sorgu = ai_yorumla(mesaj)
                video = youtube_ara(sorgu)
                
                mesaj_gonder(chat_id, video)
            except:
                pass
        
        time.sleep(2)

bot_calistir()
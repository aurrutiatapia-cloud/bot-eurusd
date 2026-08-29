import requests, os
TOKEN = os.environ.get("BOT_TOKEN", "8947962468:AAFWCYtR_6pWi2xAMmpRFjoDLlakBnw0qbY")
CHAT_ID = "5581639995"
url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
data = {"chat_id": CHAT_ID, "text": "Prueba Render - Si ves esto, funcionó 🎉"}
r = requests.post(url, data=data)
print(r.text)

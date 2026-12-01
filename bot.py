
import os
import json
import urllib.request

TOKEN = os.environ["BOT_TOKEN"]

CHAT_ID = -1003708474466
POST_ID = 85

url = f"https://api.telegram.org/bot{TOKEN}/copyMessage"

data = {
    "chat_id": CHAT_ID,
    "from_chat_id": CHAT_ID,
    "message_id": POST_ID
}

request = urllib.request.Request(
    url,
    data=json.dumps(data).encode("utf-8"),
    headers={"Content-Type": "application/json"}
)

with urllib.request.urlopen(request) as response:
    result = json.loads(response.read())

if result.get("ok"):
    print("Post successfully copied!")
else:
    raise Exception(result)

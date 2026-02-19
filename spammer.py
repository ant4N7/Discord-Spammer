import requests
import time

# --- CONFIGURATION ---
# Treat this like a password. Do NOT share it!
TOKEN = "PASTE_YOUR_TOKEN_HERE" 

# The IDs of the 3 spam channels in aZapatos's server
CHANNEL_IDS = ["ID_1", "ID_2", "ID_3"] 

MESSAGE = "Ant's Automated Update: Staying Sharp and Coding."

def send_message(channel_id):
    url = f"https://discord.com/api/v9/channels/{channel_id}/messages"
    headers = {"Authorization": TOKEN}
    payload = {"content": MESSAGE}
    
    try:
        r = requests.post(url, headers=headers, json=payload)
        if r.status_code == 200:
            print(f"[{time.strftime('%H:%M:%S')}] Success in {channel_id}")
        else:
            print(f"Error {r.status_code}: {r.text}")
    except Exception as e:
        print(f"Connection error: {e}")

# --- THE MAIN LOOP ---
print("Bot active. Press Ctrl+C to stop.")

while True:
    for channel in CHANNEL_IDS:
        send_message(channel)
        time.sleep(2) # Short 2-second gap between channels to avoid being flagged
    
    print("Cycle complete. Waiting 30 minutes...")
    time.sleep(1800) # 1800 seconds = 30 minutes
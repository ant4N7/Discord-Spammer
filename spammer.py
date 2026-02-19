import requests
import time
import config

# --- CONFIGURATION ---
# Treat this like a password. Do NOT share it!
TOKEN = config.TOKEN 

# The IDs of the 3 spam channels in aZapatos's server
CHANNEL_IDS = ["1471337996308582420", "1333653684890108006", "1056292681011175552"] 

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
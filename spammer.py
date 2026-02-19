import requests
import time
import sys

# --- CONFIGURATION ---
# Safety logic to prevent token leaks in tracebacks
try:
    import config
    TOKEN = config.TOKEN
except Exception:
    print("Error: Could not load config.py. Make sure the file exists and is formatted correctly.")
    sys.exit(1)

# The IDs of the 3 spam channels in aZapatos's server
CHANNEL_MAP = [
    ("1471337996308582420", "<:centio:1330091423373987911>"), 
    ("1333653684890108006", "Fr"),
    ("1056292681011175552", "<:mspaintshoe:1134242442971983873>")] 

def send_message(channel_id, message):
    url = f"https://discord.com/api/v9/channels/{channel_id}/messages"
    headers = {"Authorization": TOKEN}
    payload = {"content": message}
    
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
try:
    while True:
        for channel, message in CHANNEL_MAP:
            send_message(channel, message)
            time.sleep(2) # Short 2-second gap between channels to avoid being flagged
        
        print(f"Cycle complete at {time.strftime('%H:%M:%S')}. Waiting 30 minutes...")
        time.sleep(1802) # 1802 seconds = 30 minutes 2 seconds
except KeyboardInterrupt:
    print("\n[!] Ant's Bot is shutting down. Stay sharp! 🤠")

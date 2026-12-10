import json
import os
import subprocess
import time
import urllib.request

out_dir = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121"
edge_path = r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"
user_data = r"C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch\cdp_verify"
port = 9333

cmd = [
    edge_path,
    "--headless=new",
    "--disable-gpu",
    f"--remote-debugging-port={port}",
    f"--user-data-dir={user_data}",
    "--window-size=1440,1024",
    "about:blank"
]
proc = subprocess.Popen(cmd)
time.sleep(1.5)

try:
    req = urllib.request.urlopen(f"http://127.0.0.1:{port}/json")
    tabs = json.loads(req.read().decode())
    ws_url = tabs[0]["webSocketDebuggerUrl"]
    print("Edge CDP connected:", ws_url)
    
    # We can use python websocket or simple CDP commands
    import socket
    # Let's write a node script which has native websocket built-in!
finally:
    proc.terminate()

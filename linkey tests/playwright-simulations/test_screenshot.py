import subprocess
import time
import os
from PIL import Image
import numpy as np

out_path = r'C:\Users\Vinay Suthar\.gemini\antigravity\brain\f3b76da2-d5f7-4897-b649-ca9081ff4121\scratch\rendered_links.png'
if os.path.exists(out_path):
    os.remove(out_path)

cmd = [
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    '--headless=new',
    '--disable-gpu',
    '--hide-scrollbars',
    '--user-data-dir=C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\edge_profile',
    f'--screenshot={out_path}',
    '--window-size=1440,1024',
    '--virtual-time-budget=3000',
    'http://127.0.0.1:5200/#/links'
]

res = subprocess.run(cmd, capture_output=True, text=True)
print("Edge returncode:", res.returncode)

if os.path.exists(out_path):
    im = Image.open(out_path)
    arr = np.array(im.convert('L'))
    print("Screenshot captured! Size:", im.size, "Non-white pixels:", np.sum(arr < 250))
else:
    print("Screenshot failed to save.")

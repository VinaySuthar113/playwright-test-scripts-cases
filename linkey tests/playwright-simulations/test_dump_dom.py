import subprocess

cmd = [
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
    '--headless=new',
    '--disable-gpu',
    '--user-data-dir=C:\\Users\\Vinay Suthar\\.gemini\\antigravity\\brain\\f3b76da2-d5f7-4897-b649-ca9081ff4121\\scratch\\edge_profile2',
    '--dump-dom',
    '--virtual-time-budget=5000',
    'http://127.0.0.1:5200/#/links'
]

res = subprocess.run(cmd, capture_output=True, text=True, encoding='utf-8', errors='ignore')
print("DOM output length:", len(res.stdout))
print(res.stdout[:1000])
if len(res.stdout) > 1000:
    print("...")
    print(res.stdout[-1000:])

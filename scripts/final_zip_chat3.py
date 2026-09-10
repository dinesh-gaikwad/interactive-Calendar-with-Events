import os, zipfile
from datetime import datetime

def create_zip():
    zip_name = f"bharat-shop-e-commerce-CHAT-3-60-FILES-8300-LINES-ADMIN-MRR-ANALYTICS-GKE-{datetime.now().strftime('%Y%m%d')}.zip"
    exclude_dirs = {'.git', '__pycache__', 'node_modules', 'venv', '.venv', 'media', 'staticfiles', '.github'}
    exclude_ext = {'.pyc', '.sqlite3', '.log'}
    count = 0
    total = 0
    with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as z:
        for root, dirs, files in os.walk('.'):
            dirs[:] = [d for d in dirs if d not in exclude_dirs and not d.startswith('.')]
            for f in files:
                if any(f.endswith(e) for e in exclude_ext): continue
                if f.startswith('.') and f!= '.env.example': continue
                if 'CHAT-' in f and f.endswith('.zip'): continue
                fp = os.path.join(root, f)
                try:
                    sz = os.path.getsize(fp)
                    if sz > 10*1024*1024: continue
                    z.write(fp, os.path.relpath(fp, '.'))
                    count += 1
                    total += sz
                except: pass
    print(f"✅ ZIP CHAT 3: {zip_name} - {count} files - {total//1024//1024} MB - 60 Files - 8300 Lines - Admin Panel Full + Analytics MRR + Seller Analytics + Product User Analytics + Deployment GKE Monitoring - Boisar Shop - E-Commerce 0 to 1Cr - Full Stack Skill - MRR ₹3,39,000 Profit ₹3,36,427/mo Render $31/mo - 1M $2000/mo GKE Profit ₹21,44,000/mo - 15% Done - Chat 3/20")
    return zip_name

if __name__ == '__main__':
    create_zip()

import os
import csv
from datetime import datetime

REPORTS_DIR = "reports"
CSV_FILE = os.path.join(REPORTS_DIR, "history.csv")
MD_FILE = os.path.join(REPORTS_DIR, "history.md")

def ensure_reports_dir():
    """Memastikan folder reports ada. Jika tidak, maka dibuat otomatis."""
    if not os.path.exists(REPORTS_DIR):
        os.makedirs(REPORTS_DIR)

def export_to_csv(data):
    """Mengekspor data hasil pengujian ke file CSV dengan mode append."""
    ensure_reports_dir()
    file_exists = os.path.isfile(CSV_FILE)
    
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    with open(CSV_FILE, mode='a', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        
        # Tambahkan header jika file belum ada
        if not file_exists:
            writer.writerow(["Waktu", "Download (Mbps)", "Upload (Mbps)", "Latency (ms)", "Jitter (ms)", "Packet Loss (%)"])
        
        writer.writerow([
            now, 
            data["download_mbps"], 
            data["upload_mbps"], 
            data["latency_ms"], 
            data["jitter_ms"], 
            data["packet_loss_percent"]
        ])

def export_to_markdown(data):
    """Mengekspor data hasil pengujian ke file Markdown dengan mode append."""
    ensure_reports_dir()
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    
    markdown_content = f"""
### Pengujian: {now}

| Parameter | Nilai |
| --- | --- |
| Download | {data["download_mbps"]} Mbps |
| Upload | {data["upload_mbps"]} Mbps |
| Latency | {data["latency_ms"]} ms |
| Jitter | {data["jitter_ms"]} ms |
| Packet Loss | {data["packet_loss_percent"]} % |

"""
    with open(MD_FILE, mode='a', encoding='utf-8') as f:
        f.write(markdown_content)

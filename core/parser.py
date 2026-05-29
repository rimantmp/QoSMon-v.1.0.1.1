import json

def parse_result(json_str):
    """Mem-parsing output JSON dari Ookla menjadi dictionary metrik."""
    try:
        data = json.loads(json_str)
    except json.JSONDecodeError as e:
        raise ValueError(f"Gagal mem-parsing JSON: {e}")
    
    # Menghitung throughput (Ookla memberikan nilai dalam bytes per second)
    # 1 byte/s = 8 bit/s. 1 Mbps = 1,000,000 bit/s
    download_bandwidth = data.get("download", {}).get("bandwidth", 0)
    upload_bandwidth = data.get("upload", {}).get("bandwidth", 0)
    
    download_mbps = (download_bandwidth * 8) / 1000000
    upload_mbps = (upload_bandwidth * 8) / 1000000
    
    # Mendapatkan Latency dan Jitter
    latency = data.get("ping", {}).get("latency", 0.0)
    jitter = data.get("ping", {}).get("jitter", 0.0)
    
    # Mendapatkan Packet Loss
    packet_loss = data.get("packetLoss", 0.0)

    return {
        "download_mbps": round(download_mbps, 2),
        "upload_mbps": round(upload_mbps, 2),
        "latency_ms": round(latency, 2),
        "jitter_ms": round(jitter, 2),
        "packet_loss_percent": round(packet_loss, 2)
    }

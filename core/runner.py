import subprocess
import os

def run_speedtest():
    """Menjalankan file bin/speedtest.exe dan mengembalikan output JSON."""
    executable = os.path.join("bin", "speedtest.exe")
    
    if not os.path.exists(executable):
        raise FileNotFoundError(f"File executable tidak ditemukan di {executable}")

    args = [executable, "--accept-license", "--accept-gdpr", "-f", "json"]
    
    # Menjalankan subprocess, menangkap output stdout
    # Gunakan check=True agar error jika speedtest gagal berjalan
    result = subprocess.run(args, capture_output=True, text=True, check=True)
    return result.stdout

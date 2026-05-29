import os
import time
from colorama import init, Fore, Style

# Inisialisasi colorama
init(autoreset=True)

# =========================
# Data Hasil QoS
# =========================
download = "91.8 Mbps"
upload = "53.6 Mbps"
latency = "27.75 ms"
jitter = "4.0 ms"
packet_loss = "0 %"

# =========================
# Bersihkan terminal
# =========================
os.system("cls" if os.name == "nt" else "clear")

# =========================
# Header Box
# =========================
print(Fore.WHITE + "┌────────────────────────────────────┐")
print(Fore.WHITE + "│ " + Fore.CYAN + "QoSMon - Terminal QoS Testing Tool" + Fore.WHITE + " │")
print(Fore.WHITE + "│ " + Fore.LIGHTWHITE_EX + Style.DIM + "Sesuai standar pengujian jaringan" + "   " + Fore.WHITE + "│")
print(Fore.WHITE + "└────────────────────────────────────┘")

print()
print(Fore.CYAN + "Memulai pengujian QoS...")
print()

# Simulasi loading
time.sleep(1)

# =========================
# Judul
# =========================
print(Fore.WHITE + Style.BRIGHT + "           Hasil Pengujian QoS")
print()

# =========================
# Tabel
# =========================
print(Fore.WHITE + "┌──────────────────┬─────────────┐")
print(Fore.WHITE + "│ " + Style.BRIGHT + "Parameter        " + Fore.WHITE + "│ " + Style.BRIGHT + "Nilai      " + Fore.WHITE + "│")
print(Fore.WHITE + "├──────────────────┼─────────────┤")

print(Fore.WHITE + "│ " + Fore.CYAN + "Download         " + Fore.WHITE + "│ " + Fore.GREEN + f"{download:<11}" + Fore.WHITE + " │")
print(Fore.WHITE + "│ " + Fore.CYAN + "Upload           " + Fore.WHITE + "│ " + Fore.GREEN + f"{upload:<11}" + Fore.WHITE + " │")
print(Fore.WHITE + "│ " + Fore.CYAN + "Latency / Delay  " + Fore.WHITE + "│ " + Fore.GREEN + f"{latency:<11}" + Fore.WHITE + " │")
print(Fore.WHITE + "│ " + Fore.CYAN + "Jitter           " + Fore.WHITE + "│ " + Fore.GREEN + f"{jitter:<11}" + Fore.WHITE + " │")
print(Fore.WHITE + "│ " + Fore.CYAN + "Packet Loss      " + Fore.WHITE + "│ " + Fore.GREEN + f"{packet_loss:<11}" + Fore.WHITE + " │")

print(Fore.WHITE + "└──────────────────┴─────────────┘")
print()

# =========================
# Footer
# =========================
print(
    Fore.GREEN + "✔ "
    + Fore.WHITE + "Hasil berhasil disimpan ke "
    + Style.BRIGHT + "reports/history.csv"
    + Style.NORMAL + " dan "
    + Style.BRIGHT + "reports/history.md"
)
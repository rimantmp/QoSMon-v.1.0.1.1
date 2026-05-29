"""
Sampel Output QoSMon - Simulasi Hasil Pengujian QoS
Menampilkan seluruh data yang digunakan dalam Bab 4.3 Analisis dan Pembahasan
"""
import sys
import time

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich import box
    from rich.columns import Columns
    from rich.align import Align
except ImportError:
    print("[!] Installing rich...")
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "rich", "-q"])
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich import box
    from rich.columns import Columns
    from rich.align import Align

import sys
import os

# Fix Windows encoding
if sys.platform == "win32":
    os.environ["PYTHONIOENCODING"] = "utf-8"
    sys.stdout.reconfigure(encoding="utf-8")

console = Console(width=110, force_terminal=True)

# === DATA PENGUJIAN (sesuai bab4_2 & bab4_3) ===
TESTS = [
    {
        "no": 1, "lokasi": "Ruang Guru", "sesi": "Jam Sibuk (09.00-11.00)",
        "waktu": "2025-05-14 09:32:18",
        "download": 35.40, "upload": 18.50, "latency": 27.75, "jitter": 4.20, "packet_loss": 0.00,
        "server": "Makassar - Telkom Indonesia", "isp": "Telkom Indonesia",
    },
    {
        "no": 2, "lokasi": "Ruang Guru", "sesi": "Jam Sepi (14.00-15.00)",
        "waktu": "2025-05-14 14:15:42",
        "download": 72.80, "upload": 42.35, "latency": 16.40, "jitter": 1.85, "packet_loss": 0.00,
        "server": "Makassar - Telkom Indonesia", "isp": "Telkom Indonesia",
    },
    {
        "no": 3, "lokasi": "Lab. Komputer", "sesi": "Jam Sibuk (09.00-11.00)",
        "waktu": "2025-05-15 10:05:33",
        "download": 25.60, "upload": 14.20, "latency": 38.50, "jitter": 12.50, "packet_loss": 0.80,
        "server": "Makassar - Telkom Indonesia", "isp": "Telkom Indonesia",
    },
    {
        "no": 4, "lokasi": "Lab. Komputer", "sesi": "Jam Sepi (14.00-15.00)",
        "waktu": "2025-05-15 14:22:10",
        "download": 58.45, "upload": 35.70, "latency": 22.30, "jitter": 3.40, "packet_loss": 0.00,
        "server": "Makassar - Telkom Indonesia", "isp": "Telkom Indonesia",
    },
    {
        "no": 5, "lokasi": "Ruang Kelas Blok A", "sesi": "Jam Sibuk (09.00-11.00)",
        "waktu": "2025-05-16 09:48:55",
        "download": 15.80, "upload": 8.36, "latency": 65.20, "jitter": 39.39, "packet_loss": 2.10,
        "server": "Makassar - Telkom Indonesia", "isp": "Telkom Indonesia",
    },
    {
        "no": 6, "lokasi": "Ruang Kelas Blok A", "sesi": "Jam Sepi (14.00-15.00)",
        "waktu": "2025-05-16 14:08:27",
        "download": 48.50, "upload": 26.40, "latency": 28.45, "jitter": 5.72, "packet_loss": 0.00,
        "server": "Makassar - Telkom Indonesia", "isp": "Telkom Indonesia",
    },
]

# TIPHON classification
def get_throughput_idx(pct):
    if pct > 75: return 4, "Sangat Memuaskan"
    if pct >= 50: return 3, "Memuaskan"
    if pct >= 25: return 2, "Kurang Memuaskan"
    return 1, "Jelek"

def get_pl_idx(pl):
    if pl <= 3: return 4, "Sangat Memuaskan"
    if pl <= 15: return 3, "Memuaskan"
    if pl <= 25: return 2, "Kurang Memuaskan"
    return 1, "Jelek"

def get_delay_idx(d):
    if d < 150: return 4, "Sangat Memuaskan"
    if d <= 300: return 3, "Memuaskan"
    if d <= 450: return 2, "Kurang Memuaskan"
    return 1, "Jelek"

def get_jitter_idx(j):
    if j <= 20: return 4, "Sangat Memuaskan"
    if j <= 50: return 3, "Memuaskan"
    if j <= 75: return 2, "Kurang Memuaskan"
    return 1, "Jelek"

def idx_color(idx):
    return {4: "dark_green", 3: "dark_orange3", 2: "red", 1: "bold red"}.get(idx, "black")

def print_single_result(t):
    """Print a single QoSMon test result."""
    tp_avg = (t["download"] + t["upload"]) / 2
    tp_pct = tp_avg  # karena bandwidth total 100 Mbps

    tp_idx, tp_cat = get_throughput_idx(tp_pct)
    pl_idx, pl_cat = get_pl_idx(t["packet_loss"])
    dl_idx, dl_cat = get_delay_idx(t["latency"])
    jt_idx, jt_cat = get_jitter_idx(t["jitter"])
    avg_idx = (tp_idx + pl_idx + dl_idx + jt_idx) / 4

    # Header
    header = Text()
    header.append("QoSMon", style="bold dark_cyan")
    header.append(" - Terminal QoS Testing Tool\n", style="grey50")
    header.append(f"Pengujian #{t['no']}", style="bold black")
    header.append(f"  |  {t['lokasi']}", style="bold dark_magenta")
    header.append(f"  |  {t['sesi']}", style="grey50")

    console.print(Panel(header, border_style="dark_cyan", box=box.DOUBLE))

    # Connection info
    info_table = Table(show_header=False, box=None, padding=(0, 2))
    info_table.add_column(style="grey50", width=16)
    info_table.add_column()
    info_table.add_row("Waktu", f"[black]{t['waktu']}[/]")
    info_table.add_row("Server", f"[black]{t['server']}[/]")
    info_table.add_row("ISP", f"[black]{t['isp']}[/]")
    info_table.add_row("Lokasi Uji", f"[bold black]{t['lokasi']}[/]")
    console.print(info_table)
    console.print()

    # Speed results
    speed = Table(title="Hasil Pengukuran Kecepatan", box=box.ROUNDED,
                  title_style="bold black", border_style="dark_blue")
    speed.add_column("Parameter", style="dark_cyan", width=22)
    speed.add_column("Nilai", justify="right", width=15)
    speed.add_column("Satuan", width=10)

    speed.add_row("Download", f"[bold dark_green]{t['download']:.2f}[/]", "Mbps")
    speed.add_row("Upload", f"[bold dark_blue]{t['upload']:.2f}[/]", "Mbps")
    speed.add_row("Throughput Avg", f"[bold black]{tp_avg:.2f}[/]", "Mbps")
    console.print(speed)
    console.print()

    # QoS Parameters
    qos = Table(title="Parameter Quality of Service (QoS)", box=box.ROUNDED,
                title_style="bold black", border_style="dark_orange3")
    qos.add_column("Parameter", style="dark_cyan", width=16)
    qos.add_column("Nilai", justify="right", width=12)
    qos.add_column("Indeks", justify="center", width=8)
    qos.add_column("Kategori TIPHON", width=22)

    qos.add_row(
        "Throughput", f"{tp_pct:.2f} %",
        f"[{idx_color(tp_idx)}]{tp_idx}[/]",
        f"[{idx_color(tp_idx)}]{tp_cat}[/]"
    )
    qos.add_row(
        "Packet Loss", f"{t['packet_loss']:.2f} %",
        f"[{idx_color(pl_idx)}]{pl_idx}[/]",
        f"[{idx_color(pl_idx)}]{pl_cat}[/]"
    )
    qos.add_row(
        "Latency/Delay", f"{t['latency']:.2f} ms",
        f"[{idx_color(dl_idx)}]{dl_idx}[/]",
        f"[{idx_color(dl_idx)}]{dl_cat}[/]"
    )
    qos.add_row(
        "Jitter", f"{t['jitter']:.2f} ms",
        f"[{idx_color(jt_idx)}]{jt_idx}[/]",
        f"[{idx_color(jt_idx)}]{jt_cat}[/]"
    )

    qos.add_section()
    avg_color = idx_color(round(avg_idx))
    qos.add_row(
        "[bold]Rata-rata Indeks[/]", "",
        f"[bold {avg_color}]{avg_idx:.2f}[/]",
        f"[bold {avg_color}]{get_throughput_idx(avg_idx * 25)[1] if avg_idx >= 3.5 else ('Memuaskan' if avg_idx >= 2.5 else 'Kurang Memuaskan')}[/]"
    )
    console.print(qos)


def print_summary():
    """Print the full summary/recapitulation table."""
    console.print()
    console.rule("[bold dark_cyan]REKAPITULASI INDEKS QoS - STANDAR TIPHON[/]", style="dark_cyan")
    console.print()

    summary = Table(
        title="Tabel 4.15 - Rekapitulasi Indeks QoS Jaringan WLAN SMK Negeri 3 Toraja Utara",
        box=box.DOUBLE_EDGE, border_style="dark_cyan", title_style="bold black",
        caption="Sumber: Hasil Analisis Data, 2025", caption_style="grey50 italic"
    )
    summary.add_column("No", justify="center", width=4, style="grey50")
    summary.add_column("Titik Uji", width=20)
    summary.add_column("Sesi", width=12)
    summary.add_column("Throughput\n(%)", justify="center", width=12)
    summary.add_column("Idx", justify="center", width=4)
    summary.add_column("PL\n(%)", justify="center", width=8)
    summary.add_column("Idx", justify="center", width=4)
    summary.add_column("Delay\n(ms)", justify="center", width=8)
    summary.add_column("Idx", justify="center", width=4)
    summary.add_column("Jitter\n(ms)", justify="center", width=8)
    summary.add_column("Idx", justify="center", width=4)
    summary.add_column("Avg\nIdx", justify="center", width=6, style="bold")

    total_avg = 0
    for t in TESTS:
        tp_avg = (t["download"] + t["upload"]) / 2
        tp_pct = tp_avg
        tp_idx, _ = get_throughput_idx(tp_pct)
        pl_idx, _ = get_pl_idx(t["packet_loss"])
        dl_idx, _ = get_delay_idx(t["latency"])
        jt_idx, _ = get_jitter_idx(t["jitter"])
        avg = (tp_idx + pl_idx + dl_idx + jt_idx) / 4
        total_avg += avg

        summary.add_row(
            str(t["no"]),
            t["lokasi"],
            t["sesi"].split(" (")[0],
            f"{tp_pct:.2f}",
            f"[{idx_color(tp_idx)}]{tp_idx}[/]",
            f"{t['packet_loss']:.2f}",
            f"[{idx_color(pl_idx)}]{pl_idx}[/]",
            f"{t['latency']:.2f}",
            f"[{idx_color(dl_idx)}]{dl_idx}[/]",
            f"{t['jitter']:.2f}",
            f"[{idx_color(jt_idx)}]{jt_idx}[/]",
            f"[{idx_color(round(avg))}]{avg:.2f}[/]",
        )

    overall = total_avg / len(TESTS)
    summary.add_section()
    oc = idx_color(round(overall))
    summary.add_row(
        "", "[bold]RATA-RATA KESELURUHAN[/]", "", "", "", "", "", "", "", "", "",
        f"[bold {oc}]{overall:.2f}[/]"
    )

    console.print(summary)
    console.print()

    # Overall verdict
    if overall >= 3.5:
        verdict_cat = "Sangat Memuaskan"
        verdict_color = "green"
    elif overall >= 2.5:
        verdict_cat = "Memuaskan"
        verdict_color = "dark_orange3"
    elif overall >= 1.5:
        verdict_cat = "Kurang Memuaskan"
        verdict_color = "red"
    else:
        verdict_cat = "Jelek"
        verdict_color = "bold red"

    verdict = Text()
    verdict.append("KESIMPULAN KUALITAS JARINGAN\n\n", style="bold black")
    verdict.append("Rata-rata Indeks QoS: ", style="black")
    verdict.append(f"{overall:.2f}", style=f"bold {verdict_color}")
    verdict.append(f"  ->  Kategori: ", style="black")
    verdict.append(f"{verdict_cat}", style=f"bold {verdict_color}")
    verdict.append(f"\n\nBerdasarkan standar TIPHON, jaringan WLAN\n", style="grey50")
    verdict.append("SMK Negeri 3 Toraja Utara ", style="bold black")
    verdict.append(f"tergolong [{verdict_cat}].", style="grey50")

    console.print(Panel(verdict, border_style=verdict_color, box=box.DOUBLE,
                        title="[bold]Penilaian Akhir[/]"))


def main():
    # Set white background using ANSI OSC sequences (works in Windows Terminal)
    if sys.platform == "win32":
        # OSC 11 = set background, OSC 10 = set foreground
        sys.stdout.write("\033]11;rgb:ff/ff/ff\033\\")  # white background
        sys.stdout.write("\033]10;rgb:00/00/00\033\\")  # black foreground
        sys.stdout.flush()
        os.system('color F0')  # fallback for legacy CMD
    console.print()
    banner = Text()
    banner.append("  QoSMon  ", style="bold white on dark_blue")
    banner.append("  Terminal QoS Testing Tool  ", style="bold dark_cyan")
    banner.append("  v1.0  ", style="grey50")
    console.print(Panel(banner, border_style="dark_blue", box=box.HEAVY))
    console.print("[grey50]SMK Negeri 3 Toraja Utara - Analisis QoS Jaringan WLAN[/]")
    console.print("[grey50]Bandwidth Total: 100 Mbps | ISP: IndiHome (Telkom Indonesia)[/]")
    console.print()
    console.rule("[bold black]Hasil Pengujian Per Titik Uji[/]", style="dark_blue")

    for i, t in enumerate(TESTS):
        console.print()
        print_single_result(t)
        if i < len(TESTS) - 1:
            console.print()
            console.rule(style="grey70")

    print_summary()
    console.print()


if __name__ == "__main__":
    main()

"""
QoSMon v2 - Terminal QoS Testing Tool (Multi-Session)
Menjalankan pengujian QoS secara real menggunakan Ookla Speedtest CLI
dengan konfigurasi sesi yang dapat diatur oleh pengguna.

Penggunaan:
  python qosmon.py                   # Mode interaktif
  python qosmon.py --preset          # Gunakan preset 6
"""
import sys
import os
import time
from datetime import datetime

# Fix Windows encoding
if sys.platform == "win32":
    os.environ["PYTHONIOENCODING"] = "utf-8"
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

try:
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich.prompt import Prompt, IntPrompt, Confirm
    from rich import box
except ImportError:
    import subprocess as _sp
    _sp.check_call([sys.executable, "-m", "pip", "install", "rich", "-q"])
    from rich.console import Console
    from rich.table import Table
    from rich.panel import Panel
    from rich.text import Text
    from rich.prompt import Prompt, IntPrompt, Confirm
    from rich import box

from core.runner import run_speedtest
from core.parser import parse_result

console = Console(width=110, force_terminal=True)

BANDWIDTH_TOTAL = 100  # Mbps

# ===================== TIPHON CLASSIFICATION =====================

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
    return {4: "green", 3: "yellow", 2: "red", 1: "bold red"}.get(idx, "white")

def overall_category(avg):
    if avg >= 3.5: return "Sangat Memuaskan", "green"
    if avg >= 2.5: return "Memuaskan", "yellow"
    if avg >= 1.5: return "Kurang Memuaskan", "red"
    return "Jelek", "bold red"

# ===================== EXPORTER =====================

REPORTS_DIR = "reports"

def ensure_reports():
    os.makedirs(REPORTS_DIR, exist_ok=True)

def export_session_csv(results):
    """Export all session results to CSV."""
    ensure_reports()
    path = os.path.join(REPORTS_DIR, "qos_sessions.csv")
    import csv
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["No", "Lokasi", "Sesi", "Waktu", "Download (Mbps)", "Upload (Mbps)",
                     "Throughput Avg (Mbps)", "Latency (ms)", "Jitter (ms)", "Packet Loss (%)",
                     "Idx Throughput", "Idx PL", "Idx Delay", "Idx Jitter", "Avg Indeks"])
        for r in results:
            w.writerow([
                r["no"], r["lokasi"], r["sesi"], r["waktu"],
                r["download"], r["upload"], r["tp_avg"],
                r["latency"], r["jitter"], r["packet_loss"],
                r["tp_idx"], r["pl_idx"], r["dl_idx"], r["jt_idx"], r["avg_idx"]
            ])
    return path

def export_session_md(results):
    """Export all session results to Markdown."""
    ensure_reports()
    path = os.path.join(REPORTS_DIR, "qos_sessions.md")
    with open(path, "w", encoding="utf-8") as f:
        f.write("# Laporan Pengujian QoS - QoSMon\n\n")
        f.write(f"Tanggal: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n")
        f.write("## Rekapitulasi Hasil\n\n")
        f.write("| No | Lokasi | Sesi | Download | Upload | Avg | Latency | Jitter | PL | Idx |\n")
        f.write("|----|--------|------|----------|--------|-----|---------|--------|----|-----|\n")
        for r in results:
            f.write(f"| {r['no']} | {r['lokasi']} | {r['sesi']} | "
                    f"{r['download']:.2f} | {r['upload']:.2f} | {r['tp_avg']:.2f} | "
                    f"{r['latency']:.2f} | {r['jitter']:.2f} | {r['packet_loss']:.2f} | "
                    f"{r['avg_idx']:.2f} |\n")
        if results:
            grand = sum(r["avg_idx"] for r in results) / len(results)
            cat, _ = overall_category(grand)
            f.write(f"\n**Rata-rata Indeks Keseluruhan: {grand:.2f} ({cat})**\n")
    return path

# ===================== DISPLAY =====================

def print_banner():
    banner = Text()
    banner.append("  QoSMon v2  ", style="bold white on blue")
    banner.append("  Terminal QoS Testing Tool (Multi-Session)  ", style="bold cyan")
    console.print(Panel(banner, border_style="blue", box=box.HEAVY))
    console.print("[dim]Pengujian QoS Jaringan WLAN - Standar TIPHON[/]")
    console.print(f"[dim]Bandwidth Referensi: {BANDWIDTH_TOTAL} Mbps[/]")
    console.print()


def print_single_result(r):
    """Display one test result with TIPHON classification."""
    header = Text()
    header.append("QoSMon", style="bold cyan")
    header.append(" - Terminal QoS Testing Tool\n", style="dim")
    header.append(f"Pengujian #{r['no']}", style="bold white")
    header.append(f"  |  {r['lokasi']}", style="bold magenta")
    header.append(f"  |  {r['sesi']}", style="dim")

    console.print(Panel(header, border_style="cyan", box=box.DOUBLE))

    # Connection info
    info = Table(show_header=False, box=None, padding=(0, 2))
    info.add_column(style="dim", width=16)
    info.add_column()
    info.add_row("Waktu", f"[white]{r['waktu']}[/]")
    info.add_row("Server", f"[white]{r.get('server', 'Auto-detected')}[/]")
    info.add_row("ISP", f"[white]{r.get('isp', 'Detected')}[/]")
    info.add_row("Lokasi Uji", f"[bold]{r['lokasi']}[/]")
    console.print(info)
    console.print()

    # Speed table
    speed = Table(title="Hasil Pengukuran Kecepatan", box=box.ROUNDED,
                  title_style="bold white", border_style="blue")
    speed.add_column("Parameter", style="cyan", width=22)
    speed.add_column("Nilai", justify="right", width=15)
    speed.add_column("Satuan", width=10)
    speed.add_row("Download", f"[bold green]{r['download']:.2f}[/]", "Mbps")
    speed.add_row("Upload", f"[bold blue]{r['upload']:.2f}[/]", "Mbps")
    speed.add_row("Throughput Avg", f"[bold white]{r['tp_avg']:.2f}[/]", "Mbps")
    console.print(speed)
    console.print()

    # QoS table with TIPHON
    qos = Table(title="Parameter Quality of Service (QoS)", box=box.ROUNDED,
                title_style="bold white", border_style="yellow")
    qos.add_column("Parameter", style="cyan", width=16)
    qos.add_column("Nilai", justify="right", width=12)
    qos.add_column("Indeks", justify="center", width=8)
    qos.add_column("Kategori TIPHON", width=22)

    c = idx_color(r["tp_idx"])
    qos.add_row("Throughput", f"{r['tp_pct']:.2f} %", f"[{c}]{r['tp_idx']}[/]", f"[{c}]{r['tp_cat']}[/]")
    c = idx_color(r["pl_idx"])
    qos.add_row("Packet Loss", f"{r['packet_loss']:.2f} %", f"[{c}]{r['pl_idx']}[/]", f"[{c}]{r['pl_cat']}[/]")
    c = idx_color(r["dl_idx"])
    qos.add_row("Latency/Delay", f"{r['latency']:.2f} ms", f"[{c}]{r['dl_idx']}[/]", f"[{c}]{r['dl_cat']}[/]")
    c = idx_color(r["jt_idx"])
    qos.add_row("Jitter", f"{r['jitter']:.2f} ms", f"[{c}]{r['jt_idx']}[/]", f"[{c}]{r['jt_cat']}[/]")

    qos.add_section()
    ac = idx_color(round(r["avg_idx"]))
    avg_cat, _ = overall_category(r["avg_idx"])
    qos.add_row("[bold]Rata-rata[/]", "", f"[bold {ac}]{r['avg_idx']:.2f}[/]", f"[bold {ac}]{avg_cat}[/]")
    console.print(qos)


def print_summary(results):
    """Print the full recapitulation table."""
    console.print()
    console.rule("[bold cyan]REKAPITULASI INDEKS QoS - STANDAR TIPHON[/]", style="cyan")
    console.print()

    tbl = Table(
        title="Rekapitulasi Indeks QoS Jaringan WLAN",
        box=box.DOUBLE_EDGE, border_style="cyan", title_style="bold white",
        caption="Sumber: Hasil Pengujian QoSMon", caption_style="dim italic"
    )
    tbl.add_column("No", justify="center", width=4, style="dim")
    tbl.add_column("Lokasi", width=20)
    tbl.add_column("Sesi", width=14)
    tbl.add_column("TP (%)", justify="center", width=9)
    tbl.add_column("Idx", justify="center", width=4)
    tbl.add_column("PL (%)", justify="center", width=8)
    tbl.add_column("Idx", justify="center", width=4)
    tbl.add_column("Delay", justify="center", width=8)
    tbl.add_column("Idx", justify="center", width=4)
    tbl.add_column("Jitter", justify="center", width=8)
    tbl.add_column("Idx", justify="center", width=4)
    tbl.add_column("Avg", justify="center", width=6, style="bold")

    for r in results:
        tbl.add_row(
            str(r["no"]), r["lokasi"], r["sesi"],
            f"{r['tp_pct']:.2f}", f"[{idx_color(r['tp_idx'])}]{r['tp_idx']}[/]",
            f"{r['packet_loss']:.2f}", f"[{idx_color(r['pl_idx'])}]{r['pl_idx']}[/]",
            f"{r['latency']:.2f}", f"[{idx_color(r['dl_idx'])}]{r['dl_idx']}[/]",
            f"{r['jitter']:.2f}", f"[{idx_color(r['jt_idx'])}]{r['jt_idx']}[/]",
            f"[{idx_color(round(r['avg_idx']))}]{r['avg_idx']:.2f}[/]",
        )

    grand = sum(r["avg_idx"] for r in results) / len(results) if results else 0
    tbl.add_section()
    gc = idx_color(round(grand))
    tbl.add_row("", "[bold]RATA-RATA KESELURUHAN[/]", "", "", "", "", "", "", "", "", "", f"[bold {gc}]{grand:.2f}[/]")
    console.print(tbl)
    console.print()

    # Verdict
    cat, color = overall_category(grand)
    verdict = Text()
    verdict.append("KESIMPULAN KUALITAS JARINGAN\n\n", style="bold white")
    verdict.append("Rata-rata Indeks QoS: ", style="white")
    verdict.append(f"{grand:.2f}", style=f"bold {color}")
    verdict.append("  ->  Kategori: ", style="white")
    verdict.append(cat, style=f"bold {color}")
    console.print(Panel(verdict, border_style=color, box=box.DOUBLE, title="[bold]Penilaian Akhir[/]"))


# ===================== SESSION CONFIG =====================

def get_sessions_interactive():
    """Interactively configure test sessions."""
    sessions = []

    console.print("[bold]Konfigurasi Sesi Pengujian[/]")
    console.print("[dim]Tentukan jumlah, nama, lokasi, dan waktu setiap sesi.[/]\n")

    n = IntPrompt.ask("[cyan]Berapa jumlah sesi pengujian?[/]", default=6)

    for i in range(1, n + 1):
        console.print(f"\n[bold yellow]--- Sesi #{i} ---[/]")
        lokasi = Prompt.ask(f"  [cyan]Lokasi pengujian[/]", default=f"Titik {i}")
        sesi = Prompt.ask(f"  [cyan]Nama sesi[/]", default="Jam Sibuk")
        waktu = Prompt.ask(f"  [cyan]Waktu pengujian (HH:MM)[/]", default=datetime.now().strftime("%H:%M"))
        sessions.append({"no": i, "lokasi": lokasi, "sesi": sesi, "waktu": waktu})

    return sessions


def get_sessions_preset():
    """Return preset sessions matching the research data."""
    return [
        {"no": 1, "lokasi": "Ruang Guru", "sesi": "Jam Sibuk", "waktu": "09:30"},
        {"no": 2, "lokasi": "Ruang Guru", "sesi": "Jam Sepi", "waktu": "14:15"},
        {"no": 3, "lokasi": "Lab. Komputer", "sesi": "Jam Sibuk", "waktu": "10:05"},
        {"no": 4, "lokasi": "Lab. Komputer", "sesi": "Jam Sepi", "waktu": "14:22"},
        {"no": 5, "lokasi": "Ruang Kelas Blok A", "sesi": "Jam Sibuk", "waktu": "09:48"},
        {"no": 6, "lokasi": "Ruang Kelas Blok A", "sesi": "Jam Sepi", "waktu": "14:08"},
    ]


# ===================== MAIN =====================

def run_test(session_info):
    """Run a single speedtest and return classified result dict."""
    no = session_info["no"]
    lokasi = session_info["lokasi"]
    sesi = session_info["sesi"]

    console.print(f"\n[bold blue]Pengujian #{no}[/] - [magenta]{lokasi}[/] ({sesi})")

    json_output = ""
    with console.status(f"[bold green]Menguji jaringan... ({lokasi} - {sesi})", spinner="dots"):
        try:
            json_output = run_speedtest()
        except FileNotFoundError:
            console.print("[bold red]Error:[/] speedtest.exe tidak ditemukan di bin/")
            console.print("[dim]Pastikan file bin/speedtest.exe sudah ada.[/]")
            return None
        except Exception as e:
            console.print(f"[bold red]Error saat pengujian:[/] {e}")
            return None

    try:
        data = parse_result(json_output)
    except Exception as e:
        console.print(f"[bold red]Gagal parsing hasil:[/] {e}")
        return None

    # Classify
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    dl = data["download_mbps"]
    ul = data["upload_mbps"]
    tp_avg = round((dl + ul) / 2, 2)
    tp_pct = round(tp_avg / BANDWIDTH_TOTAL * 100, 2)
    latency = data["latency_ms"]
    jitter = data["jitter_ms"]
    pl = data["packet_loss_percent"]

    tp_idx, tp_cat = get_throughput_idx(tp_pct)
    pl_idx, pl_cat = get_pl_idx(pl)
    dl_idx, dl_cat = get_delay_idx(latency)
    jt_idx, jt_cat = get_jitter_idx(jitter)
    avg_idx = round((tp_idx + pl_idx + dl_idx + jt_idx) / 4, 2)

    return {
        "no": no, "lokasi": lokasi, "sesi": sesi, "waktu": now,
        "download": dl, "upload": ul, "tp_avg": tp_avg, "tp_pct": tp_pct,
        "latency": latency, "jitter": jitter, "packet_loss": pl,
        "tp_idx": tp_idx, "tp_cat": tp_cat,
        "pl_idx": pl_idx, "pl_cat": pl_cat,
        "dl_idx": dl_idx, "dl_cat": dl_cat,
        "jt_idx": jt_idx, "jt_cat": jt_cat,
        "avg_idx": avg_idx,
        "server": "Auto-detected",
        "isp": "Detected",
    }


def main():
    console.clear()
    print_banner()

    # Choose mode
    if "--preset" in sys.argv:
        sessions = get_sessions_preset()
        console.print("[bold green]Mode preset:[/] 6 sesi penelitian (sesuai Bab 4.2)")
    else:
        sessions = get_sessions_interactive()

    # Show configured sessions
    console.print()
    cfg = Table(title="Konfigurasi Sesi Pengujian", box=box.ROUNDED, border_style="blue")
    cfg.add_column("No", justify="center", width=4)
    cfg.add_column("Lokasi", width=24)
    cfg.add_column("Sesi", width=16)
    cfg.add_column("Waktu", width=10)
    for s in sessions:
        cfg.add_row(str(s["no"]), s["lokasi"], s["sesi"], s["waktu"])
    console.print(cfg)
    console.print()

    if not Confirm.ask("[yellow]Mulai pengujian sekarang?[/]", default=True):
        console.print("[dim]Pengujian dibatalkan.[/]")
        return

    # Run all tests
    console.print()
    console.rule("[bold]Memulai Pengujian QoS[/]", style="blue")

    results = []
    for session in sessions:
        result = run_test(session)
        if result:
            results.append(result)
            console.print()
            print_single_result(result)
            console.print()
            console.rule(style="dim")
        else:
            console.print(f"[red]Sesi #{session['no']} gagal, melewati...[/]")

    if not results:
        console.print("[bold red]Tidak ada hasil pengujian yang berhasil.[/]")
        return

    # Summary
    print_summary(results)

    # Export
    csv_path = export_session_csv(results)
    md_path = export_session_md(results)
    console.print(f"\n[bold green]Laporan disimpan:[/]")
    console.print(f"  CSV : [italic]{csv_path}[/]")
    console.print(f"  MD  : [italic]{md_path}[/]")
    console.print()


if __name__ == "__main__":
    main()

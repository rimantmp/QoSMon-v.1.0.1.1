import sys
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from core.runner import run_speedtest
from core.parser import parse_result
from core.exporter import export_to_csv, export_to_markdown

console = Console()

def print_banner():
    banner = "[bold cyan]QoSMon[/bold cyan] - [yellow]Terminal QoS Testing Tool[/yellow]\n[italic]Sesuai standar pengujian jaringan[/italic]"
    console.print(Panel(banner, expand=False))

def main():
    print_banner()
    
    console.print("\n[bold blue]Memulai pengujian QoS...[/bold blue]")
    
    # Animasi loading saat menjalankan subprocess
    json_output = ""
    with console.status("[bold green]Menguji jaringan menggunakan speedtest.exe...", spinner="dots"):
        try:
            json_output = run_speedtest()
        except FileNotFoundError as e:
            console.print(f"[bold red]Error:[/bold red] {e}")
            console.print("Pastikan Anda sudah mengunduh Ookla Speedtest CLI dan menempatkan [bold]speedtest.exe[/bold] di dalam folder [bold]bin/[/bold].")
            sys.exit(1)
        except Exception as e:
            console.print(f"[bold red]Terjadi kesalahan saat pengujian:[/bold red] {e}")
            sys.exit(1)
            
    # Parsing hasil
    try:
        data = parse_result(json_output)
    except Exception as e:
        console.print(f"[bold red]Gagal mem-parsing hasil pengujian:[/bold red] {e}")
        console.print(f"Output mentah:\n{json_output}")
        sys.exit(1)
        
    # Menampilkan tabel
    table = Table(title="Hasil Pengujian QoS")
    table.add_column("Parameter", justify="left", style="cyan", no_wrap=True)
    table.add_column("Nilai", justify="right", style="green")
    
    table.add_row("Download", f"{data['download_mbps']} Mbps")
    table.add_row("Upload", f"{data['upload_mbps']} Mbps")
    table.add_row("Latency / Delay", f"{data['latency_ms']} ms")
    table.add_row("Jitter", f"{data['jitter_ms']} ms")
    table.add_row("Packet Loss", f"{data['packet_loss_percent']} %")
    
    console.print()
    console.print(table)
    
    # Export ke CSV dan Markdown
    try:
        export_to_csv(data)
        export_to_markdown(data)
        console.print("\n[bold green]✓[/bold green] Hasil berhasil disimpan ke [italic]reports/history.csv[/italic] dan [italic]reports/history.md[/italic]")
    except Exception as e:
        console.print(f"\n[bold red]Error saat menyimpan laporan:[/bold red] {e}")

if __name__ == "__main__":
    main()

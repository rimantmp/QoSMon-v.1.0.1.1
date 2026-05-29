"""
Simulasi output ping google.com -n 5 untuk setiap titik pengujian
Menggunakan nilai Delay TEPAT dari data pengukuran Bab 4.2
untuk perhitungan Delay rata-rata dan Jitter
"""
import sys
import os

if sys.platform == "win32":
    os.environ["PYTHONIOENCODING"] = "utf-8"
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

IP = "216.239.38.120"
HOST = "forcesafesearch.google.com"
TTL = 245
BYTES = 32

# Data delay TEPAT per titik uji (dari perhitungan Bab 4.2)
TESTS = [
    {
        "no": 1,
        "lokasi": "Ruang Guru",
        "sesi": "Jam Sibuk",
        "delays": [25.10, 28.30, 29.40, 26.85, 29.10],
        # Delay_rata = 138.75 / 5 = 27.75 ms
    },
    {
        "no": 2,
        "lokasi": "Ruang Guru",
        "sesi": "Jam Sepi",
        "delays": [15.20, 17.50, 16.80, 15.90, 16.60],
        # Delay_rata = 82.00 / 5 = 16.40 ms
    },
    {
        "no": 3,
        "lokasi": "Lab. Komputer",
        "sesi": "Jam Sibuk",
        "delays": [36.20, 40.10, 38.80, 37.50, 39.90],
        # Delay_rata = 192.50 / 5 = 38.50 ms
    },
    {
        "no": 4,
        "lokasi": "Lab. Komputer",
        "sesi": "Jam Sepi",
        "delays": [21.40, 23.10, 22.50, 21.80, 22.70],
        # Delay_rata = 111.50 / 5 = 22.30 ms
    },
    {
        "no": 5,
        "lokasi": "Ruang Kelas Blok A",
        "sesi": "Jam Sibuk",
        "delays": [60.50, 68.30, 64.70, 62.80, 69.70],
        # Delay_rata = 326.00 / 5 = 65.20 ms
    },
    {
        "no": 6,
        "lokasi": "Ruang Kelas Blok A",
        "sesi": "Jam Sepi",
        "delays": [27.30, 29.60, 28.10, 27.90, 29.35],
        # Delay_rata = 142.25 / 5 = 28.45 ms
    },
]


def simulate_ping(test):
    """Print ping output with exactly 5 packets using exact delay values."""
    delays = test["delays"]
    n = len(delays)
    d_min = min(delays)
    d_max = max(delays)
    d_avg = sum(delays) / n

    # Format delays as integer ms for ping display (Windows ping shows integer ms)
    d_int = [round(d) for d in delays]
    d_min_int = min(d_int)
    d_max_int = max(d_int)
    d_avg_int = round(sum(d_int) / len(d_int))

    print(f"\nPS C:\\Users\\Lenovo-One> ping google.com -n {n}")
    print(f"\nPinging {HOST} [{IP}] with {BYTES} bytes of data:")

    for t in d_int:
        print(f"Reply from {IP}: bytes={BYTES} time={t}ms TTL={TTL}")

    print(f"\nPing statistics for {IP}:")
    print(f"    Packets: Sent = {n}, Received = {n}, Lost = 0 (0% loss),")
    print(f"Approximate round trip times in milli-seconds:")
    print(f"    Minimum = {d_min_int}ms, Maximum = {d_max_int}ms, Average = {d_avg_int}ms")
    print(f"PS C:\\Users\\Lenovo-One>")


def main():
    # Set white background
    if sys.platform == "win32":
        sys.stdout.write("\033]11;rgb:ff/ff/ff\033\\")
        sys.stdout.write("\033]10;rgb:00/00/00\033\\")
        sys.stdout.flush()
        os.system('color F0')

    print("=" * 72)
    print("  PENGUJIAN DELAY (PING) - 5 Paket Per Titik Uji")
    print("  SMK Negeri 3 Toraja Utara")
    print("  Target: google.com")
    print("=" * 72)

    for test in TESTS:
        print()
        print("-" * 72)
        print(f"  Pengujian #{test['no']}")
        print(f"  Titik Uji : {test['lokasi']}")
        print(f"  Sesi      : {test['sesi']}")

        # Show exact delay values and calculation
        delays = test["delays"]
        delays_str = "; ".join(f"{d:.2f}".replace(".", ",") for d in delays)
        total = sum(delays)
        avg = total / len(delays)
        print(f"  Delay     : {delays_str} ms")
        print(f"  Rata-rata : ({total:.2f}/{len(delays)}) = {avg:.2f} ms".replace(".", ","))
        print("-" * 72)

        simulate_ping(test)

    print()
    print("=" * 72)
    print("  RINGKASAN DELAY SELURUH TITIK UJI")
    print("=" * 72)
    print()
    print(f"  {'No':<4} {'Lokasi':<22} {'Sesi':<12} {'Min':>6} {'Max':>6} {'Avg':>8}")
    print(f"  {'─'*4} {'─'*22} {'─'*12} {'─'*6} {'─'*6} {'─'*8}")
    for test in TESTS:
        d = test["delays"]
        avg = sum(d) / len(d)
        print(f"  {test['no']:<4} {test['lokasi']:<22} {test['sesi']:<12} "
              f"{min(d):>5.1f}  {max(d):>5.1f}  {avg:>7.2f}")
    print()
    grand_avg = sum(sum(t["delays"]) / len(t["delays"]) for t in TESTS) / len(TESTS)
    print(f"  Rata-rata Delay Keseluruhan: {grand_avg:.2f} ms")
    print("=" * 72)
    print()


if __name__ == "__main__":
    main()

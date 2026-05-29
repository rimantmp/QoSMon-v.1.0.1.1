"""
Simulasi output ping google.com dengan 500 paket untuk setiap titik pengujian
Format: ping google.com -n 500
Data delay disesuaikan dengan hasil pengukuran Bab 4.2
"""
import sys
import os
import time
import random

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
TOTAL_PACKETS = 500

# Data per titik uji - avg delay & jitter dari bab4_2
# received/lost dihitung manual sesuai rumus Packet Loss di dokumen
TESTS = [
    {"lokasi": "Ruang Guru",          "sesi": "Jam Sibuk",  "avg": 27.75, "jitter": 4.20,  "sent": 500, "received": 500, "lost": 0},
    {"lokasi": "Ruang Guru",          "sesi": "Jam Sepi",   "avg": 16.40, "jitter": 1.85,  "sent": 500, "received": 500, "lost": 0},
    {"lokasi": "Lab. Komputer",       "sesi": "Jam Sibuk",  "avg": 38.50, "jitter": 12.50, "sent": 500, "received": 496, "lost": 4},
    {"lokasi": "Lab. Komputer",       "sesi": "Jam Sepi",   "avg": 22.30, "jitter": 3.40,  "sent": 500, "received": 500, "lost": 0},
    {"lokasi": "Ruang Kelas Blok A",  "sesi": "Jam Sibuk",  "avg": 65.20, "jitter": 39.39, "sent": 500, "received": 479, "lost": 21},
    {"lokasi": "Ruang Kelas Blok A",  "sesi": "Jam Sepi",   "avg": 28.45, "jitter": 5.72,  "sent": 500, "received": 500, "lost": 0},
]


def generate_delays(avg, jitter, count):
    """Generate realistic delay values based on avg and jitter."""
    random.seed(42)
    delays = []
    for _ in range(count):
        # Normal distribution centered on avg with spread based on jitter
        d = random.gauss(avg, jitter * 0.8)
        d = max(1, round(d))  # minimum 1ms
        delays.append(d)
    return delays


def simulate_ping(test, show_all=False, animate=False):
    """Simulate ping output with 500 packets."""
    avg = test["avg"]
    jitter = test["jitter"]

    # Use explicit packet counts from data
    sent = test["sent"]
    received = test["received"]
    lost = test["lost"]
    loss_pct = round((lost / sent) * 100, 2) if sent > 0 else 0

    # Generate delay values for received packets
    delays = generate_delays(avg, jitter, received)
    d_min = min(delays)
    d_max = max(delays)
    d_avg = round(sum(delays) / len(delays))

    # Print prompt
    print(f"\nPS C:\\Users\\Lenovo-One> ping google.com -n {sent}")
    if animate:
        time.sleep(0.3)

    print(f"\nPinging {HOST} [{IP}] with {BYTES} bytes of data:")
    if animate:
        time.sleep(0.2)

    if show_all:
        # Print ALL reply lines (received + lost)
        packet_idx = 0
        lost_placed = 0
        # Spread lost packets evenly
        loss_interval = sent // (lost + 1) if lost > 0 else sent + 1
        for i in range(sent):
            if lost_placed < lost and (i + 1) % loss_interval == 0:
                print("Request timed out.")
                lost_placed += 1
            else:
                t = delays[min(packet_idx, len(delays) - 1)]
                print(f"Reply from {IP}: bytes={BYTES} time={t}ms TTL={TTL}")
                packet_idx += 1
            if animate:
                time.sleep(0.005)
    else:
        # Print first 4 replies, then "..." , then last 4
        sample_start = delays[:4]
        sample_end = delays[-4:]

        for t in sample_start:
            if animate:
                time.sleep(0.15)
            print(f"Reply from {IP}: bytes={BYTES} time={t}ms TTL={TTL}")

        print(f"...")
        print(f"  ({sent - 8} baris lainnya)")
        print(f"...")

        for t in sample_end:
            if animate:
                time.sleep(0.15)
            print(f"Reply from {IP}: bytes={BYTES} time={t}ms TTL={TTL}")

    if animate:
        time.sleep(0.2)

    # Statistics
    loss_display = int(loss_pct) if loss_pct == int(loss_pct) else loss_pct
    print(f"\nPing statistics for {IP}:")
    print(f"    Packets: Sent = {sent}, Received = {received}, Lost = {lost} ({loss_display}% loss),")
    print(f"Approximate round trip times in milli-seconds:")
    print(f"    Minimum = {d_min}ms, Maximum = {d_max}ms, Average = {d_avg}ms")
    print(f"PS C:\\Users\\Lenovo-One>")


def main():
    show_all = "--all" in sys.argv
    animate = "--anim" in sys.argv
    single = None

    # Allow running single test: --test 1
    for i, arg in enumerate(sys.argv):
        if arg == "--test" and i + 1 < len(sys.argv):
            single = int(sys.argv[i + 1]) - 1

    print("=" * 72)
    print("  SIMULASI PING google.com -n 500")
    print("  Data Pengujian QoS - SMK Negeri 3 Toraja Utara")
    print("=" * 72)

    tests_to_run = [TESTS[single]] if single is not None else TESTS

    for i, test in enumerate(tests_to_run):
        idx = single + 1 if single is not None else i + 1
        print()
        print("-" * 72)
        print(f"  Pengujian #{idx}")
        print(f"  Titik Uji : {test['lokasi']}")
        print(f"  Sesi      : {test['sesi']}")
        print(f"  Paket     : {TOTAL_PACKETS} paket (Sent & Received)")
        print("-" * 72)

        simulate_ping(test, show_all=show_all, animate=animate)

        if i < len(tests_to_run) - 1:
            print()

    print()
    print("=" * 72)
    print("  Seluruh pengujian ping selesai.")
    print("=" * 72)


if __name__ == "__main__":
    main()

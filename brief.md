"Buatkan saya kode Python untuk aplikasi pengujian QoS (Quality of Service) berbasis CLI/Terminal.

Batasan Utama:

Jangan menggunakan iperf3 atau library speedtest-cli bawaan Python.

Wajib mengeksekusi file eksternal bin/speedtest.exe menggunakan modul subprocess.

Gunakan argumen: bin/speedtest.exe --accept-license --accept-gdpr -f json agar output dalam format JSON.

Desain Aplikasi & Struktur Folder:

main.py: Menu utama CLI.

core/runner.py: Menjalankan subprocess dengan animasi loading.

core/parser.py: Mem-parsing JSON untuk mendapatkan: Throughput (Download/Upload dalam Mbps), Latency/Delay (ms), Jitter (ms), dan Packet Loss (%).

core/exporter.py: Berisi logika untuk menyimpan hasil.

Penyimpanan Riwayat (Exporter)
Setelah mendapatkan hasil, program harus otomatis menyimpannya ke dalam folder reports/:

Export ke CSV (reports/history.csv): Buka file dengan mode append (a). Jika file belum ada, buatkan baris header: Waktu, Download (Mbps), Upload (Mbps), Latency (ms), Jitter (ms), Packet Loss (%). Tambahkan baris baru untuk setiap pengujian.

Export ke Markdown (reports/history.md): Buka file dengan mode append. Tambahkan hasil uji dalam bentuk tabel Markdown yang rapi, diawali dengan heading ### Pengujian: [Tanggal & Waktu saat ini].

Tampilan:
Gunakan library rich untuk menampilkan tabel hasil secara real-time di terminal sebelum data tersebut dikirim ke exporter.py. Pastikan program bisa membuat folder reports/ secara otomatis jika folder tersebut belum ada saat program pertama kali dijalankan."


Struktur Folder
QoSMon/
│
├── bin/
│   └── speedtest.exe         # File executable Ookla
│
├── core/
│   ├── __init__.py
│   ├── runner.py             # Menjalankan subprocess speedtest
│   ├── parser.py             # Parsing output JSON
│   └── exporter.py           # (BARU) Logika untuk menyimpan ke CSV dan Markdown
│
├── reports/                  # (BARU) Folder untuk menyimpan hasil pengujian
│   ├── history.csv           # File riwayat data berbasis koma
│   └── history.md            # File riwayat data berbasis teks berformat
│
├── main.py                   # Entry point (tampilan terminal)
└── requirements.txt          # Library tambahan

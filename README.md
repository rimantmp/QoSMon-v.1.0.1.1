# QoSMon

QoSMon adalah aplikasi CLI berbasis Python untuk melakukan pengujian Quality of Service (QoS) jaringan menggunakan Ookla Speedtest CLI. Aplikasi ini mengeksekusi `bin/speedtest.exe`, membaca output JSON, lalu menampilkan dan menyimpan hasil pengukuran dalam format CSV dan Markdown.

## Fitur

- Pengujian kecepatan download dan upload dalam Mbps.
- Pengukuran latency/delay, jitter, dan packet loss.
- Tampilan hasil pengujian di terminal menggunakan `rich`.
- Ekspor otomatis hasil pengujian ke folder `reports/`.
- Mode pengujian tunggal melalui `main.py`.
- Mode multi-sesi melalui `qosmon.py`.
- Klasifikasi QoS berdasarkan indeks TIPHON pada mode multi-sesi.

## Struktur Proyek

```text
QoSMon/
|-- bin/
|   |-- speedtest.exe
|   `-- speedtest.md
|-- core/
|   |-- __init__.py
|   |-- runner.py
|   |-- parser.py
|   `-- exporter.py
|-- reports/
|   |-- history.csv
|   |-- history.md
|   |-- qos_sessions.csv
|   `-- qos_sessions.md
|-- main.py
|-- qosmon.py
|-- requirements.txt
`-- README.md
```

## Kebutuhan

- Python 3.x
- Windows, karena proyek menggunakan `bin/speedtest.exe`
- Ookla Speedtest CLI yang diletakkan di folder `bin/`
- Koneksi internet aktif

Dependensi Python:

```text
rich==13.7.0
```

## Instalasi

1. Masuk ke folder proyek:

```bash
cd QoSMon
```

2. Buat virtual environment, opsional tetapi disarankan:

```bash
python -m venv .venv
```

3. Aktifkan virtual environment:

```bash
.venv\Scripts\activate
```

4. Install dependensi:

```bash
pip install -r requirements.txt
```

5. Pastikan file berikut tersedia:

```text
bin/speedtest.exe
```

## Cara Menjalankan

### Mode Pengujian Tunggal

Gunakan `main.py` untuk menjalankan satu kali pengujian QoS.

```bash
python main.py
```

Mode ini akan:

- menjalankan `bin/speedtest.exe --accept-license --accept-gdpr -f json`;
- mem-parsing hasil JSON;
- menampilkan tabel hasil di terminal;
- menyimpan riwayat ke `reports/history.csv` dan `reports/history.md`.

### Mode Multi-Sesi

Gunakan `qosmon.py` untuk menjalankan beberapa sesi pengujian dengan lokasi, nama sesi, dan waktu yang dapat diatur.

```bash
python qosmon.py
```

Mode ini akan meminta konfigurasi sesi secara interaktif.

### Mode Preset

Gunakan argumen `--preset` untuk menjalankan 6 sesi bawaan.

```bash
python qosmon.py --preset
```

## Parameter yang Diukur

| Parameter | Keterangan |
| --- | --- |
| Download | Kecepatan unduh dalam Mbps |
| Upload | Kecepatan unggah dalam Mbps |
| Latency/Delay | Waktu tunda jaringan dalam ms |
| Jitter | Variasi delay dalam ms |
| Packet Loss | Persentase paket yang hilang |

Pada `qosmon.py`, throughput dihitung dari rata-rata download dan upload, lalu dibandingkan dengan bandwidth referensi `100 Mbps` untuk mendapatkan persentase throughput.

## Klasifikasi TIPHON

Mode multi-sesi menggunakan indeks TIPHON untuk menilai kualitas jaringan.

| Parameter | Indeks 4 | Indeks 3 | Indeks 2 | Indeks 1 |
| --- | --- | --- | --- | --- |
| Throughput | > 75% | 50% - 75% | 25% - 49% | < 25% |
| Packet Loss | 0% - 3% | > 3% - 15% | > 15% - 25% | > 25% |
| Delay | < 150 ms | 150 - 300 ms | 301 - 450 ms | > 450 ms |
| Jitter | 0 - 20 ms | > 20 - 50 ms | > 50 - 75 ms | > 75 ms |

Kategori akhir dihitung dari rata-rata indeks throughput, packet loss, delay, dan jitter.

## Output Laporan

### Pengujian Tunggal

File yang dibuat atau diperbarui:

```text
reports/history.csv
reports/history.md
```

`history.csv` menyimpan data dengan kolom:

```text
Waktu, Download (Mbps), Upload (Mbps), Latency (ms), Jitter (ms), Packet Loss (%)
```

### Pengujian Multi-Sesi

File yang dibuat ulang:

```text
reports/qos_sessions.csv
reports/qos_sessions.md
```

Laporan multi-sesi berisi rekapitulasi tiap sesi, nilai parameter QoS, indeks TIPHON, dan rata-rata indeks keseluruhan.

## Alur Kerja Aplikasi

1. Program menjalankan `bin/speedtest.exe` dengan modul `subprocess`.
2. Speedtest CLI menghasilkan output JSON.
3. `core/parser.py` mengambil nilai download, upload, latency, jitter, dan packet loss.
4. Hasil ditampilkan di terminal menggunakan tabel `rich`.
5. Data disimpan ke folder `reports/`.
6. Pada mode multi-sesi, hasil tiap sesi diklasifikasikan menggunakan standar TIPHON.

## Catatan

- Aplikasi membutuhkan akses internet saat pengujian.
- File `speedtest.exe` harus berada di folder `bin/`.
- Speedtest CLI dijalankan dengan argumen persetujuan lisensi:

```bash
bin/speedtest.exe --accept-license --accept-gdpr -f json
```

- Jika `bin/speedtest.exe` tidak ditemukan, aplikasi akan menampilkan pesan error.
- Folder `reports/` akan dibuat otomatis jika belum tersedia.

## Lisensi Speedtest CLI

QoSMon menggunakan executable eksternal Ookla Speedtest CLI. Penggunaan Speedtest CLI mengikuti ketentuan lisensi, terms of use, dan privacy policy dari Ookla.

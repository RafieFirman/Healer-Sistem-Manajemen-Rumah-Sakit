# Healer — Sistem Manajemen Rumah Sakit

Aplikasi desktop sederhana untuk membantu proses administrasi layanan rumah sakit, mulai dari pendaftaran konsultasi, pengelolaan antrean, jadwal dokter, hingga pencatatan rekam medis. Proyek ini dikembangkan menggunakan **Python**, **Kivy**, dan **KivyMD**.

> **Catatan:** Healer merupakan proyek pembelajaran/prototipe. Implementasi saat ini menggunakan penyimpanan lokal berbasis JSON dan belum dirancang untuk menangani data pasien atau operasional rumah sakit sungguhan.

## Gambaran Proyek

Healer menyediakan antarmuka untuk dua jenis pengguna, yaitu pasien dan pegawai rumah sakit. Pasien dapat melihat daftar poli/dokter, membuat pendaftaran konsultasi, serta melihat riwayat konsultasi. Pegawai dapat memantau antrean, mengelola jadwal, dan menginput rekam medis.

## Fitur

### Pasien
- **Login dan registrasi akun** dengan pilihan peran pasien atau pegawai rumah sakit.
- **Daftar poli dan dokter** dengan informasi spesialisasi, jadwal, dan slot yang tersedia. Data dokter pada versi ini masih didefinisikan secara statis di dalam kode.
- **Pendaftaran konsultasi/kontrol** dengan pilihan poli, tanggal, jam, nama pasien, dan keluhan.
- **Nomor antrean** dibuat ketika pendaftaran konsultasi disimpan.
- **Riwayat konsultasi** untuk melihat informasi kunjungan, diagnosis, status pembayaran, dan resep obat yang tersedia.

### Pegawai Rumah Sakit
- **Daftar antrean pasien** dalam bentuk tabel, pencarian berdasarkan nomor antrean/nama, serta filter berdasarkan poli.
- **Pengubahan status antrean** menjadi Menunggu, Dipanggil, atau Selesai.
- **Manajemen jadwal dokter** untuk menambah jadwal, memperbarui jumlah slot, dan menghapus jadwal.
- **Rekam medis** untuk mencatat nama pasien, keluhan, diagnosis, obat, tindakan, dan tanggal.

## Teknologi

| Teknologi | Penggunaan |
|---|---|
| Python | Bahasa pemrograman utama dan logika aplikasi |
| Kivy | Framework antarmuka aplikasi desktop |
| KivyMD | Komponen antarmuka bergaya Material Design |
| JSON | Penyimpanan data lokal untuk akun, antrean, jadwal, dan rekam medis |

## Struktur Repository

```text
Healer-Sistem-Manajemen-Rumah-Sakit/
├── main.py                    # Entry point dan konfigurasi ScreenManager
├── manajemen_rs.kv            # Layout antarmuka menggunakan Kivy Language
├── login_screen.py            # Login, registrasi, dan navigasi berdasarkan role
├── pasien_main.py             # Screen menu utama pasien
├── pegawai_main.py            # Screen menu utama pegawai
├── daftar_poli.py             # Daftar dan pencarian dokter/poli
├── daftar_konsul.py           # Form pendaftaran konsultasi dan pembuatan antrean
├── daftar_antrean.py          # Tabel, filter, pencarian, dan status antrean
├── jadwal_screen.py           # Pengelolaan jadwal dokter
├── rekam_medis.py             # Input dan tampilan data rekam medis
├── riwayat_konsul.py          # Tampilan riwayat konsultasi pasien
├── accounts.json              # Data akun dan hash password lokal
├── antrean.json               # Data antrean konsultasi
├── jadwal.json                # Data jadwal dokter
├── rekam_medis_export.json    # Data rekam medis
└── riwayat_konsultasi.json    # Data riwayat konsultasi
```

## Persyaratan

- Python 3.9 atau versi yang kompatibel dengan versi Kivy/KivyMD yang dipasang.
- pip (Python package installer).
- Dependensi Kivy dan KivyMD.

> Repository belum menyediakan `requirements.txt` atau file pengunci versi dependensi. Karena itu, versi paket yang digunakan saat pengembangan belum dapat dipastikan dari repository.

## Instalasi dan Menjalankan Aplikasi

### 1. Clone repository

```bash
git clone https://github.com/RafieFirman/Healer-Sistem-Manajemen-Rumah-Sakit.git
cd Healer-Sistem-Manajemen-Rumah-Sakit
```

### 2. Buat virtual environment (disarankan)

Windows:

```powershell
python -m venv .venv
.venv\Scripts\activate
```

Linux/macOS:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Pasang dependensi

```bash
python -m pip install --upgrade pip
python -m pip install kivy kivymd
```

Kivy dan KivyMD memiliki kebutuhan instalasi yang dapat berbeda menurut sistem operasi dan versi Python. Ikuti panduan resmi jika instalasi paket mengalami kendala:

- [Dokumentasi instalasi Kivy](https://kivy.org/doc/stable/gettingstarted/installation.html)
- [Dokumentasi KivyMD](https://kivymd.readthedocs.io/)

### 4. Jalankan aplikasi

Pastikan terminal berada di direktori utama repository, kemudian jalankan:

```bash
python main.py
```

## Alur Penggunaan

1. Jalankan aplikasi melalui `main.py`.
2. Pada halaman awal, masuk menggunakan akun yang tersedia atau buat akun melalui formulir registrasi.
3. Pilih peran **pasien** atau **pegawai RS** ketika melakukan registrasi.
4. Pasien dapat membuka daftar poli, mendaftarkan konsultasi, dan melihat riwayat konsultasi.
5. Pegawai dapat membuka daftar antrean, memperbarui status antrean, mengelola jadwal dokter, dan mengisi rekam medis.

## Penyimpanan Data

Aplikasi saat ini memakai file JSON di direktori kerja aplikasi:

| File | Data |
|---|---|
| `accounts.json` | Username, hash password, dan role pengguna |
| `antrean.json` | Nomor antrean, nama pasien, poli, tanggal, dan status |
| `jadwal.json` | Nama dokter, hari, jam, dan jumlah slot |
| `rekam_medis_export.json` | Keluhan, diagnosis, obat, tindakan, dan tanggal |
| `riwayat_konsultasi.json` | Ringkasan kunjungan, dokter, diagnosis, pembayaran, dan resep |

File JSON akan dibaca dan diperbarui oleh aplikasi. Pastikan aplikasi memiliki izin tulis pada direktori proyek. Untuk menghindari kehilangan data, buat salinan cadangan sebelum mengubah atau menghapus file tersebut.

## Batasan Implementasi Saat Ini

Beberapa aspek berikut perlu diperhatikan ketika menjalankan atau mengembangkan proyek:

- Penyimpanan masih menggunakan file JSON lokal, bukan database terpusat.
- Daftar dokter dan sebagian informasi poli masih berupa data statis dalam kode.
- Belum tersedia backend/API, sinkronisasi antarpengguna, maupun mekanisme multi-perangkat.
- Autentikasi masih sederhana. Password menggunakan SHA-256 tanpa salt; pendekatan ini tidak memadai untuk penyimpanan password pada aplikasi produksi.
- Data antrean, jadwal, akun, dan rekam medis tidak memiliki kontrol akses serta perlindungan data yang memadai untuk penggunaan klinis.
- Validasi, konsistensi, dan relasi data lintas berkas masih perlu ditingkatkan.
- Repository belum mencantumkan versi dependensi secara eksplisit.

**Jangan gunakan data pasien nyata atau kredensial penting pada versi ini.** Sebelum digunakan di lingkungan sesungguhnya, sistem perlu ditinjau dari sisi keamanan, privasi, audit, pencadangan, validasi, serta kepatuhan terhadap ketentuan pengelolaan data kesehatan.

## Pengembangan Berikutnya

Beberapa arah pengembangan yang dapat dipertimbangkan:

- Memindahkan penyimpanan data dari JSON ke database relasional seperti PostgreSQL atau SQLite.
- Memisahkan lapisan antarmuka, logika bisnis, dan akses data.
- Menambahkan validasi dan penanganan kesalahan yang konsisten.
- Menerapkan autentikasi dengan password hashing yang sesuai (misalnya Argon2id atau bcrypt), salt, dan kontrol hak akses.
- Menghubungkan pendaftaran konsultasi dengan jadwal dokter dan kapasitas slot secara konsisten.
- Menambahkan pengujian otomatis serta dokumentasi instalasi yang mencantumkan versi dependensi.

## Kontribusi

Saran, laporan bug, dan pengembangan fitur sangat terbuka. Silakan buat *issue* untuk mendiskusikan perubahan atau ajukan *pull request* dengan penjelasan yang jelas mengenai tujuan dan dampaknya.

## Lisensi

Belum ada file lisensi yang disertakan di repository. Penggunaan ulang dan distribusi kode perlu mengikuti ketentuan yang ditetapkan oleh pemilik proyek.

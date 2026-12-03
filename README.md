# Kalkulator Target Tabungan

Aplikasi desktop Python untuk menghitung kebutuhan setoran tabungan harian dan
bulanan berdasarkan target, tabungan saat ini, dan jangka waktu. Aplikasi
menggunakan Tkinter dan tidak memerlukan Streamlit atau koneksi internet.

## Menjalankan aplikasi

Pastikan Python sudah terpasang, lalu jalankan dari folder proyek:

```bash
python app.py
```

Jendela kalkulator akan terbuka langsung. Simpan `app.py` dan `savings.py`
bersama-sama karena aplikasi menggunakan fungsi perhitungan dari `savings.py`.

## Menyimpan proyek di GitHub

Unggah file proyek ke repository GitHub sebagai penyimpanan atau untuk dibagikan.
Untuk menjalankan aplikasi di komputer lain, unduh/clone repository, lalu jalankan
`python app.py`. GitHub tidak menjalankan aplikasi desktop sebagai website.

## Pengujian

```bash
python -m unittest -v test_savings.py
```

Perhitungan mengasumsikan satu bulan terdiri dari 30 hari. Setoran dibulatkan
ke atas ke rupiah penuh agar target tercapai dalam jangka waktu yang dipilih.

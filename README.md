# Hitung Umur CLI

Program Python kecil untuk menghitung umur persis dari tanggal lahir langsung di terminal: berapa tahun, bulan, dan hari, total hari hidup, hari kelahiran, zodiak, sampai hitung mundur ulang tahun berikutnya. Tanpa internet dan tanpa library tambahan.

## Cara pakai

Hitung umur per hari ini:

```bash
python3 hitung_umur.py 2000-01-15
```

Hitung umur per tanggal tertentu:

```bash
python3 hitung_umur.py 2000-01-15 --pada 2026-12-17
```

Contoh hasil:

```text
Tanggal lahir      : Sabtu, 15 Januari 2000
Dihitung per       : Kamis, 17 Desember 2026
Umur               : 26 tahun, 11 bulan, 2 hari
Total hari hidup   : 9.833 hari (1.404 minggu 5 hari)
Zodiak             : Capricorn
Ulang tahun ke-27  : Jumat, 15 Januari 2027 (29 hari lagi)
```

## Fitur

- Umur persis dalam tahun, bulan, dan hari
- Total hari hidup, lengkap dengan hitungan minggu
- Nama hari dan bulan dalam bahasa Indonesia
- Zodiak dari tanggal lahir
- Tanggal dan hitung mundur ulang tahun berikutnya (lahir 29 Februari dirayakan 1 Maret pada tahun bukan kabisat)
- Hanya memakai library bawaan Python 3

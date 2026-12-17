#!/usr/bin/env python3
"""Hitung Umur CLI — hitung umur persis dari tanggal lahir.

Contoh:
    python3 hitung_umur.py 2000-01-15
    python3 hitung_umur.py 2000-01-15 --pada 2026-12-17
"""

import argparse
import calendar
import sys
from datetime import date

HARI = ["Senin", "Selasa", "Rabu", "Kamis", "Jumat", "Sabtu", "Minggu"]
BULAN = [
    "Januari", "Februari", "Maret", "April", "Mei", "Juni",
    "Juli", "Agustus", "September", "Oktober", "November", "Desember",
]

# (bulan, tanggal) batas akhir tiap zodiak, urut dari awal tahun.
ZODIAK = [
    ((1, 19), "Capricorn"),
    ((2, 18), "Aquarius"),
    ((3, 20), "Pisces"),
    ((4, 19), "Aries"),
    ((5, 20), "Taurus"),
    ((6, 20), "Gemini"),
    ((7, 22), "Cancer"),
    ((8, 22), "Leo"),
    ((9, 22), "Virgo"),
    ((10, 22), "Libra"),
    ((11, 21), "Scorpio"),
    ((12, 21), "Sagittarius"),
    ((12, 31), "Capricorn"),
]


def format_tanggal(tanggal):
    return f"{HARI[tanggal.weekday()]}, {tanggal.day} {BULAN[tanggal.month - 1]} {tanggal.year}"


def tambah_bulan(tanggal, jumlah_bulan):
    """Tambahkan sejumlah bulan, tanggal dijepit ke akhir bulan bila perlu."""
    total = (tanggal.year * 12 + tanggal.month - 1) + jumlah_bulan
    tahun, bulan = divmod(total, 12)
    bulan += 1
    hari = min(tanggal.day, calendar.monthrange(tahun, bulan)[1])
    return date(tahun, bulan, hari)


def hitung_umur(lahir, pada):
    """Kembalikan umur sebagai (tahun, bulan, hari)."""
    bulan_total = (pada.year - lahir.year) * 12 + (pada.month - lahir.month)
    if tambah_bulan(lahir, bulan_total) > pada:
        bulan_total -= 1
    sisa_hari = (pada - tambah_bulan(lahir, bulan_total)).days
    return bulan_total // 12, bulan_total % 12, sisa_hari


def ulang_tahun_pada_tahun(lahir, tahun):
    """Tanggal ulang tahun pada tahun tertentu.

    Lahir 29 Februari dirayakan 1 Maret pada tahun bukan kabisat.
    """
    try:
        return lahir.replace(year=tahun)
    except ValueError:
        return date(tahun, 3, 1)


def ulang_tahun_berikutnya(lahir, pada):
    kandidat = ulang_tahun_pada_tahun(lahir, pada.year)
    if kandidat < pada:
        kandidat = ulang_tahun_pada_tahun(lahir, pada.year + 1)
    return kandidat


def zodiak(lahir):
    for batas, nama in ZODIAK:
        if (lahir.month, lahir.day) <= batas:
            return nama
    return "Capricorn"


def main():
    parser = argparse.ArgumentParser(
        description="Hitung umur persis (tahun, bulan, hari) dari tanggal lahir."
    )
    parser.add_argument("tanggal_lahir", help="tanggal lahir, format YYYY-MM-DD")
    parser.add_argument(
        "--pada",
        help="hitung umur per tanggal ini (YYYY-MM-DD), bawaan: hari ini",
    )
    args = parser.parse_args()

    try:
        lahir = date.fromisoformat(args.tanggal_lahir)
        pada = date.fromisoformat(args.pada) if args.pada else date.today()
    except ValueError:
        print("Tanggal tidak valid, pakai format YYYY-MM-DD.", file=sys.stderr)
        return 1

    if lahir > pada:
        print("Tanggal lahir tidak boleh sesudah tanggal perhitungan.", file=sys.stderr)
        return 1

    tahun, bulan, hari = hitung_umur(lahir, pada)
    total_hari = (pada - lahir).days
    ultah = ulang_tahun_berikutnya(lahir, pada)
    hitung_mundur = (ultah - pada).days

    print(f"Tanggal lahir      : {format_tanggal(lahir)}")
    print(f"Dihitung per       : {format_tanggal(pada)}")
    print(f"Umur               : {tahun} tahun, {bulan} bulan, {hari} hari")
    print(f"Total hari hidup   : {total_hari:,} hari ({total_hari // 7:,} minggu {total_hari % 7} hari)".replace(",", "."))
    print(f"Zodiak             : {zodiak(lahir)}")
    if hitung_mundur == 0:
        print(f"Ulang tahun        : hari ini! Selamat ulang tahun ke-{ultah.year - lahir.year} 🎂")
    else:
        print(
            f"Ulang tahun ke-{ultah.year - lahir.year}  : {format_tanggal(ultah)} "
            f"({hitung_mundur} hari lagi)"
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())

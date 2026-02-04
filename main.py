# -*- coding: utf-8 -*-
import sys
import os
from datetime import datetime

# Atur encoding output ke UTF-8
if sys.stdout.encoding != 'utf-8':
    sys.stdout.reconfigure(encoding='utf-8')

catatan = []
target_harian = {}  # Dictionary untuk menyimpan target harian per mapel
# Contoh struktur: {"Matematika": 120, "IPA": 90}

def tambah_catatan():
    """Fungsi untuk menambahkan catatan belajar baru"""
    print("\n" + "─" * 60)
    print("\033[1m  ➕ TAMBAH CATATAN BELAJAR\033[0m")
    print("─" * 60)
    
    # Tampilkan mapel yang sudah punya target
    if len(target_harian) > 0:
        print("\n  Mapel Dengan Target Harian:")
        for idx, mapel in enumerate(target_harian.keys(), 1):
            print(f"    {idx}. {mapel} (Target: {target_harian[mapel]} Menit)")
        print("\n  Pilih Mapel Dari Daftar Di Atas Atau Tambah Yang Baru")
    
    # Meminta input dari pengguna
    mapel = input("\nMasukkan Mata Pelajaran: ")
    topik = input("Masukkan Topik Belajar: ")
    durasi = input("Masukkan Durasi Belajar (Menit): ")
    
    # Dapatkan tanggal saat ini
    tanggal = datetime.now().strftime("%d/%m/%Y %H:%M")
    
    # Membuat catatan dalam bentuk dictionary (mudah dipahami pemula)
    catatan_baru = {
        "mapel": mapel,      # Nama mata pelajaran
        "topik": topik,      # Nama topik yang dipelajari
        "durasi": durasi,    # Durasi dalam menit
        "tanggal": tanggal   # Tanggal dan waktu input
    }
    
    # Menyimpan ke dalam list catatan
    catatan.append(catatan_baru)
    print(f"\n✓ Catatan '{topik}' untuk {mapel} berhasil ditambahkan!\n")

def lihat_catatan():
    """Fungsi untuk menampilkan semua catatan belajar"""
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print("\n\033[91m⚠️  BELUM ADA CATATAN BELAJAR. SILAKAN TAMBAHKAN CATATAN TERLEBIH DAHULU!\033[0m\n")
        return
    
    # Tampilkan judul
    print("\n" + "─" * 60)
    print("\033[1m  📖 CATATAN BELAJAR\033[0m")
    print("─" * 60)
    print("  " + "─" * 54)
    
    # Tampilkan semua catatan dengan nomor urut
    for nomor, cat in enumerate(catatan, 1):
        print(f"  {nomor}. Mapel    : {cat['mapel']}")
        print(f"     Topik    : {cat['topik']}")
        print(f"     Durasi   : {cat['durasi']} Menit")
        print(f"     Tanggal  : {cat.get('tanggal', 'N/A')}")
        print("  " + "─" * 54)
    

    print()

def total_waktu():
    """Fungsi untuk menghitung total durasi belajar dari semua catatan"""
    # Cek apakah ada catatan
    if len(catatan) == 0:
        print("\n\033[91m⚠️  BELUM ADA CATATAN BELAJAR. SILAKAN TAMBAHKAN CATATAN TERLEBIH DAHULU!\033[0m\n")
        return
    
    # Hitung total durasi dari semua catatan
    total = 0
    for cat in catatan:
        total += int(cat['durasi'])
    
    # Konversi menit ke jam dan sisa menit
    jam = total // 60
    menit = total % 60
    
    # Tampilkan hasil
    print("\n" + "─" * 60)
    print("\033[1m  ⏱️ TOTAL WAKTU BELAJAR\033[0m")
    print("─" * 60)
    print(f"Total Menit : {total} Menit")
    print(f"Total Waktu : {jam} Jam {menit} Menit")
    print()

def set_target_harian():
    """Fungsi untuk menetapkan target harian per mata pelajaran"""
    print("\n" + "─" * 60)
    print("\033[1m  🎯 SET TARGET HARIAN\033[0m")
    print("─" * 60)
    
    # Minta input mata pelajaran
    mapel = input("Masukkan Mata Pelajaran: ")
    
    # Minta input target durasi
    try:
        target_durasi = int(input(f"Masukkan Target Harian Untuk {mapel} (Menit): "))
        target_harian[mapel] = target_durasi
        print(f"\n✓ Target Harian Untuk {mapel} Adalah {target_durasi} Menit\n")
    except ValueError:
        print("\n\033[91m⚠️  INPUT HARUS BERUPA ANGKA!\033[0m\n")

def lihat_progress():
    """Fungsi untuk melihat progress belajar vs target harian"""
    # Cek apakah ada target
    if len(target_harian) == 0:
        print("\n\033[91m⚠️  BELUM ADA TARGET HARIAN. SILAKAN SET TARGET TERLEBIH DAHULU!\033[0m\n")
        return
    
    print("\n" + "─" * 60)
    print("\033[1m  📊 PROGRESS HARIAN\033[0m")
    print("─" * 60)
    
    # Hitung total per mapel
    total_per_mapel = {}
    for cat in catatan:
        mapel = cat['mapel']
        durasi = int(cat['durasi'])
        if mapel not in total_per_mapel:
            total_per_mapel[mapel] = 0
        total_per_mapel[mapel] += durasi
    
    # Tampilkan progress untuk setiap target
    for mapel, target in target_harian.items():
        waktu_belajar = total_per_mapel.get(mapel, 0)
        persen = (waktu_belajar / target * 100) if target > 0 else 0
        
        print(f"\nMapel  : {mapel}")
        print(f"Target : {target} Menit")
        print(f"Belajar: {waktu_belajar} Menit")
        
        # Tentukan warna berdasarkan persentase
        if persen >= 100:
            warna = '\033[94m'  # Biru
            warna_status = '\033[92m'  # Hijau untuk highlight
            indikator = "✓ TARGET SELESAI! "
        elif persen >= 80:
            warna = '\033[94m'  # Biru
            indikator = ""
        elif persen >= 60:
            warna = '\033[92m'  # Hijau
            indikator = ""
        elif persen >= 40:
            warna = '\033[93m'  # Kuning
            indikator = ""
        elif persen >= 20:
            warna = '\033[33m'  # Oranye
            indikator = ""
        else:
            warna = '\033[91m'  # Merah
            indikator = ""
        
        # Buat progress bar
        panjang_bar = 30
        isi_bar = int((persen / 100) * panjang_bar)
        bar = '█' * isi_bar + '░' * (panjang_bar - isi_bar)
        
        # Tampilkan progress bar dengan warna
        reset = '\033[0m'
        if persen >= 100:
            print(f"Progress: {warna}{bar}{reset} {warna_status}{persen:.1f}% {indikator}{reset}")
        else:
            print(f"Progress: {warna}{bar}{reset} {warna}{persen:.1f}%{reset}")
        
        print("  " + "─" * 54)
    
    print()

def menu():
    """Menampilkan menu utama dengan tampilan resmi dan rapi"""
    print("\n" + "─" * 60)
    print("\033[1m  STUDY LOG - APLIKASI PENCATAT BELAJAR\033[0m")
    print("─" * 60)
    print("\n\033[1m  MENU UTAMA:\033[0m\n")
    print("  1. ➕ TAMBAH CATATAN BELAJAR")
    print("  2. 📖 LIHAT CATATAN BELAJAR")
    print("  3. ⏱️ TOTAL WAKTU BELAJAR")
    print("  4. 🎯 SET TARGET HARIAN")
    print("  5. 📊 LIHAT PROGRESS")
    print("  6. ❌ KELUAR")
    print("\n" + "─" * 60)

while True:
    menu()
    pilihan = input("Pilih Menu: ")

    if pilihan == "1":
        tambah_catatan()
    elif pilihan == "2":
        lihat_catatan()
    elif pilihan == "3":
        total_waktu()
    elif pilihan == "4":
        set_target_harian()
    elif pilihan == "5":
        lihat_progress()
    elif pilihan == "6":
        print("Terima kasih, terus semangat belajar!")
        break
    else:
        print("\033[91m⚠️  PILIHAN TIDAK VALID\033[0m")

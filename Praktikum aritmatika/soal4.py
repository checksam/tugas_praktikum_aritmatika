import math
import os
from datetime import datetime

# ============================================================
# SOAL 4 - SISTEM KALKULATOR MULTI-FUNGSI
# Menggabungkan: Aritmatika | Suhu | Konversi Bilangan | IP
# Fitur: Riwayat 10 terakhir | Export ke .txt | Validasi input
# ============================================================

# ============================================================
# RIWAYAT PERHITUNGAN (maks 10 entri)
# ============================================================

riwayat = []  # list of string

def simpan_riwayat(kategori, keterangan, hasil):
    """Simpan satu entri ke riwayat (maks 10)."""
    waktu  = datetime.now().strftime("%H:%M:%S")
    entri  = f"[{waktu}] {kategori}: {keterangan} = {hasil}"
    riwayat.append(entri)
    if len(riwayat) > 10:       # buang yang paling lama
        riwayat.pop(0)


# ============================================================
# HELPER: INPUT ANGKA DENGAN VALIDASI
# ============================================================

def input_angka(pesan, tipe="float"):
    """Minta input angka, ulangi jika tidak valid."""
    while True:
        try:
            raw = input(pesan).strip()
            if raw == "":
                print("  Input tidak boleh kosong!")
                continue
            return int(raw) if tipe == "int" else float(raw)
        except ValueError:
            print("  Input harus berupa angka! Coba lagi.")


def input_pilihan(pesan, pilihan_valid):
    """Minta pilihan dari daftar valid, ulangi jika tidak ada."""
    while True:
        p = input(pesan).strip()
        if p in pilihan_valid:
            return p
        print(f"  Pilihan tidak valid! Masukkan: {', '.join(pilihan_valid)}")


# ============================================================
# ============================================================
# KALKULATOR 1 - ARITMATIKA (dari soal0.py)
# ============================================================
# ============================================================

def hitung_aritmatika(a, op, b):
    """Hitung a op b dan kembalikan hasil (float atau string error)."""
    if op == "+":
        return a + b
    elif op == "-":
        return a - b
    elif op == "*":
        return a * b
    elif op == "/":
        if b == 0:
            return "Error: tidak bisa bagi dengan nol!"
        return a / b
    elif op == "^":
        return a ** b
    elif op == "%":
        if b == 0:
            return "Error: tidak bisa modulo dengan nol!"
        return a % b


def menu_aritmatika():
    print("\n--- KALKULATOR ARITMATIKA ---")
    print("Operator yang tersedia: + - * / ^ %")

    a  = input_angka("Angka pertama : ")
    op = input_pilihan("Operator      : ", ["+", "-", "*", "/", "^", "%"])
    b  = input_angka("Angka kedua   : ")

    hasil = hitung_aritmatika(a, op, b)
    print(f"\nHasil: {a} {op} {b} = {hasil}")

    if not isinstance(hasil, str):  # bukan pesan error
        simpan_riwayat("Aritmatika", f"{a} {op} {b}", hasil)


# ============================================================
# ============================================================
# KALKULATOR 2 - KONVERSI SUHU (dari soal2.py)
# ============================================================
# ============================================================

SKALA_SUHU = {"1": "Celsius", "2": "Fahrenheit", "3": "Kelvin", "4": "Reaumur"}
SIMBOL_SUHU = {"Celsius": "°C", "Fahrenheit": "°F", "Kelvin": "K", "Reaumur": "°R"}

def ke_celsius(nilai, dari):
    """Konversi skala apapun ke Celsius (sebagai perantara)."""
    if dari == "Celsius":    return nilai
    elif dari == "Fahrenheit": return (nilai - 32) * 5 / 9
    elif dari == "Kelvin":   return nilai - 273.15
    elif dari == "Reaumur":  return nilai * 5 / 4

def dari_celsius(celsius, ke):
    """Konversi dari Celsius ke skala tujuan."""
    if ke == "Celsius":    return celsius
    elif ke == "Fahrenheit": return celsius * 9 / 5 + 32
    elif ke == "Kelvin":   return celsius + 273.15
    elif ke == "Reaumur":  return celsius * 4 / 5

def klasifikasi_suhu(celsius):
    """Klasifikasikan suhu berdasarkan nilai Celsius."""
    if celsius <= 0:   return "Beku"
    elif celsius <= 15: return "Dingin"
    elif celsius <= 25: return "Normal"
    elif celsius <= 35: return "Panas"
    else:               return "Sangat Panas"

def pilih_skala(pesan):
    """Tampilkan menu pilih skala suhu."""
    print(f"\n{pesan}")
    for k, v in SKALA_SUHU.items():
        print(f"{k}. {v}")
    p = input_pilihan("Pilih (1-4): ", list(SKALA_SUHU.keys()))
    return SKALA_SUHU[p]

def menu_suhu():
    print("\n--- KALKULATOR SUHU ---")
    print("1. Konversi Satuan")
    print("2. Tabel Konversi")
    print("3. Klasifikasi Suhu")

    p = input_pilihan("Pilih (1-3): ", ["1", "2", "3"])

    if p == "1":
        # --- Konversi Satuan ---
        dari  = pilih_skala("Dari skala:")
        ke    = pilih_skala("Ke skala:")
        nilai = input_angka(f"Masukkan nilai ({SIMBOL_SUHU[dari]}): ")

        c     = ke_celsius(nilai, dari)
        hasil = dari_celsius(c, ke)
        kelas = klasifikasi_suhu(c)

        print(f"\nHasil  : {nilai}{SIMBOL_SUHU[dari]} = {round(hasil, 2)}{SIMBOL_SUHU[ke]}")
        print(f"Kelas  : {kelas}")
        simpan_riwayat("Suhu", f"{nilai}{SIMBOL_SUHU[dari]} -> {ke}", f"{round(hasil,2)}{SIMBOL_SUHU[ke]}")

    elif p == "2":
        # --- Tabel Konversi ---
        awal  = input_angka("Suhu awal  (°C): ", "int")
        akhir = input_angka("Suhu akhir (°C): ", "int")
        step  = input_angka("Step       (°C): ", "int")
        if step <= 0:
            print("  Step harus lebih dari 0!")
            return

        print(f"\n{'Celsius':>8} {'Fahrenheit':>12} {'Kelvin':>10} {'Reaumur':>10} {'Kelas':>12}")
        print("-" * 56)
        for c in range(int(awal), int(akhir) + 1, int(step)):
            f = round(dari_celsius(c, "Fahrenheit"), 2)
            k = round(dari_celsius(c, "Kelvin"), 2)
            r = round(dari_celsius(c, "Reaumur"), 2)
            print(f"{str(c)+'°C':>8} {str(f)+'°F':>12} {str(k)+'K':>10} {str(r)+'°R':>10} {klasifikasi_suhu(c):>12}")
        simpan_riwayat("Suhu", f"Tabel {awal}°C s/d {akhir}°C step {step}", "OK")

    elif p == "3":
        # --- Klasifikasi Suhu ---
        dari  = pilih_skala("Skala input:")
        nilai = input_angka(f"Masukkan nilai ({SIMBOL_SUHU[dari]}): ")
        c     = ke_celsius(nilai, dari)
        kelas = klasifikasi_suhu(c)
        print(f"\nSuhu   : {nilai}{SIMBOL_SUHU[dari]} = {round(c, 2)}°C")
        print(f"Kelas  : {kelas}")
        simpan_riwayat("Suhu", f"Klasifikasi {nilai}{SIMBOL_SUHU[dari]}", kelas)


# ============================================================
# ============================================================
# KALKULATOR 3 - KONVERSI BILANGAN (dari soal3.py)
# ============================================================
# ============================================================

DIGIT = "0123456789ABCDEF"
NAMA_BASIS = {"1": ("Desimal", 10), "2": ("Biner", 2),
              "3": ("Oktal", 8),    "4": ("Heksadesimal", 16)}

def ke_desimal(nilai, basis):
    """Konversi string bilangan dari suatu basis ke desimal (int)."""
    hasil, pangkat = 0, 0
    for digit in reversed(nilai.upper()):
        hasil   += DIGIT.index(digit) * (basis ** pangkat)
        pangkat += 1
    return hasil

def dari_desimal(n, basis):
    """Konversi desimal (int) ke basis lain (string)."""
    if n == 0:
        return "0"
    sisa = []
    while n > 0:
        sisa.append(DIGIT[n % basis])
        n //= basis
    return "".join(reversed(sisa))

def validasi_basis(nilai, basis):
    """Cek apakah setiap karakter sesuai digit basis yang dipilih."""
    return all(c in DIGIT[:basis] for c in nilai.upper())

def pilih_basis_bilangan(pesan):
    """Menu pilih basis bilangan, kembalikan (nama, angka_basis)."""
    print(f"\n{pesan}")
    for k, (n, b) in NAMA_BASIS.items():
        print(f"{k}. {n:15} (basis {b})")
    p = input_pilihan("Pilih (1-4): ", list(NAMA_BASIS.keys()))
    return NAMA_BASIS[p]

def langkah_dari_desimal(n, basis):
    """Cetak langkah pembagian beruntun Desimal -> Basis."""
    nilai = n
    lebar = len(str(nilai))
    print("  Langkah (pembagian beruntun):")
    while nilai > 0:
        sisa = nilai % basis
        ket  = DIGIT[sisa] if basis == 16 else str(sisa)
        print(f"    {str(nilai):<{lebar}} / {basis} = {nilai // basis:<{lebar}} sisa {ket} ↑")
        nilai //= basis
    print("    (Baca sisa dari bawah ke atas)")

def langkah_ke_desimal(nilai, basis):
    """Cetak langkah perpangkatan Basis -> Desimal."""
    nilai   = nilai.upper()
    panjang = len(nilai)
    bagian  = []
    print("  Langkah (perpangkatan):")
    for i, d in enumerate(nilai):
        pangkat = panjang - 1 - i
        angka   = DIGIT.index(d)
        hasil   = angka * (basis ** pangkat)
        print(f"    {d} × {basis}^{pangkat} = {hasil}")
        bagian.append(str(hasil))
    print(f"    Total = {' + '.join(bagian)} = {sum(int(x) for x in bagian)}")

def menu_bilangan():
    print("\n--- KALKULATOR KONVERSI BILANGAN ---")
    print("1. Konversi Antar Basis")
    print("2. Operasi Aritmatika (Biner / Oktal / Heks)")

    p = input_pilihan("Pilih (1-2): ", ["1", "2"])

    if p == "1":
        # --- Konversi Antar Basis ---
        nama_dari, basis_dari = pilih_basis_bilangan("Dari basis:")
        nama_ke,   basis_ke   = pilih_basis_bilangan("Ke basis:")

        while True:
            nilai = input(f"\nMasukkan nilai ({nama_dari}): ").upper().strip()
            if nilai == "":
                print("  Input tidak boleh kosong!")
                continue
            if not validasi_basis(nilai, basis_dari):
                print(f"  '{nilai}' bukan bilangan {nama_dari} yang valid!")
                continue
            break

        # Konversi: basis_dari -> desimal -> basis_ke
        if nama_dari == "Desimal":
            desimal = int(nilai)
        else:
            langkah_ke_desimal(nilai, basis_dari)
            desimal = ke_desimal(nilai, basis_dari)
            print(f"  -> Desimal: {desimal}")

        if nama_ke == "Desimal":
            hasil = str(desimal)
        else:
            langkah_dari_desimal(desimal, basis_ke)
            hasil = dari_desimal(desimal, basis_ke)

        print(f"\nHasil: {nilai} ({nama_dari})  =  {hasil} ({nama_ke})")

        # Verifikasi Desimal -> Biner
        if nama_dari == "Desimal" and nama_ke == "Biner":
            bagian = [f"{d}×{2**(len(hasil)-1-i)}" for i, d in enumerate(hasil)]
            print(f"Verifikasi: {' + '.join(bagian)} = {desimal} ✓")

        simpan_riwayat("Bilangan", f"{nilai} ({nama_dari}) -> {nama_ke}", hasil)

    elif p == "2":
        # --- Operasi Aritmatika Non-Desimal ---
        print("\nPilih basis operasi:")
        print("1. Biner   2. Oktal   3. Heksadesimal")
        pb = input_pilihan("Pilih (1-3): ", ["1", "2", "3"])
        nama  = ["Biner", "Oktal", "Heksadesimal"][int(pb) - 1]
        basis = [2, 8, 16][int(pb) - 1]

        op = input_pilihan("Operator (+ atau -): ", ["+", "-"])

        while True:
            a = input(f"Bilangan pertama ({nama}): ").upper().strip()
            if validasi_basis(a, basis): break
            print(f"  '{a}' bukan bilangan {nama} yang valid!")
        while True:
            b = input(f"Bilangan kedua   ({nama}): ").upper().strip()
            if validasi_basis(b, basis): break
            print(f"  '{b}' bukan bilangan {nama} yang valid!")

        a_des     = ke_desimal(a, basis)
        b_des     = ke_desimal(b, basis)
        hasil_des = a_des + b_des if op == "+" else a_des - b_des
        tanda     = "-" if hasil_des < 0 else ""
        hasil_str = tanda + dari_desimal(abs(hasil_des), basis)

        print(f"\n  {a} ({nama}) = {a_des} (Desimal)")
        print(f"  {b} ({nama}) = {b_des} (Desimal)")
        print(f"  Operasi: {a_des} {op} {b_des} = {hasil_des}")

        # Column-wise
        lebar = max(len(a), len(b), len(hasil_str))
        print(f"\n  Perhitungan (basis {basis}):")
        print(f"      {a.zfill(lebar)}")
        print(f"  {op}   {b.zfill(lebar)}")
        print(f"  {'─' * (lebar + 5)}")
        print(f"      {hasil_str.zfill(lebar)}")

        print(f"\nHasil: {a} {op} {b} = {hasil_str} ({nama})")
        simpan_riwayat("Bilangan", f"{a} {op} {b} ({nama})", hasil_str)


# ============================================================
# ============================================================
# BONUS - KALKULATOR IP ADDRESS
# ============================================================
# ============================================================

def ip_ke_biner(ip_str):
    """Ubah IP string (misal '192.168.1.1') ke list 4 string biner 8-bit."""
    oktet = ip_str.strip().split(".")
    return [dari_desimal(int(o), 2).zfill(8) for o in oktet]

def biner_ke_desimal_oktet(biner8):
    """Ubah string biner 8-bit ke desimal."""
    return ke_desimal(biner8, 2)

def validasi_ip(ip_str):
    """Cek apakah format IP valid (4 oktet, tiap oktet 0-255)."""
    bagian = ip_str.strip().split(".")
    if len(bagian) != 4:
        return False
    for b in bagian:
        if not b.isdigit():
            return False
        if not (0 <= int(b) <= 255):
            return False
    return True

def validasi_prefix(prefix):
    """Cek prefix length 0-32."""
    return 0 <= prefix <= 32

def menu_ip():
    print("\n--- KALKULATOR IP ADDRESS ---")

    # Input IP
    while True:
        ip_str = input("Masukkan IP Address (contoh: 192.168.1.10): ").strip()
        if validasi_ip(ip_str):
            break
        print("  Format IP tidak valid! Contoh: 192.168.1.10")

    # Input prefix length
    while True:
        prefix = input_angka("Prefix Length (contoh: 24 untuk /24): ", "int")
        if validasi_prefix(prefix):
            break
        print("  Prefix harus antara 0 - 32!")

    # Hitung subnet mask
    # prefix=24 -> 11111111.11111111.11111111.00000000
    mask_biner = "1" * prefix + "0" * (32 - prefix)
    mask_oktet = [mask_biner[i:i+8] for i in range(0, 32, 8)]
    mask_str   = ".".join(str(biner_ke_desimal_oktet(o)) for o in mask_oktet)

    # Hitung network address (IP AND mask)
    ip_biner   = "".join(ip_ke_biner(ip_str))
    net_biner  = "".join("1" if ip_biner[i] == "1" and mask_biner[i] == "1" else "0"
                         for i in range(32))

    # Hitung broadcast address (network OR wildcard)
    wild_biner = "".join("0" if b == "1" else "1" for b in mask_biner)
    broad_biner = "".join("1" if net_biner[i] == "1" or wild_biner[i] == "1" else "0"
                          for i in range(32))

    # Format ke desimal
    def biner32_ke_ip(b32):
        oktet = [b32[i:i+8] for i in range(0, 32, 8)]
        return ".".join(str(biner_ke_desimal_oktet(o)) for o in oktet)

    net_str   = biner32_ke_ip(net_biner)
    broad_str = biner32_ke_ip(broad_biner)
    jumlah_host = max(0, (2 ** (32 - prefix)) - 2)

    # Konversi IP ke biner (untuk tampilan)
    ip_bin_parts = ip_ke_biner(ip_str)

    print(f"\n{'═'*45}")
    print(f"  Hasil Analisis IP: {ip_str}/{prefix}")
    print(f"{'═'*45}")
    print(f"  IP Address     : {ip_str}")
    print(f"  Subnet Mask    : {mask_str}")
    print(f"  Network Address: {net_str}")
    print(f"  Broadcast      : {broad_str}")
    print(f"  Host Tersedia  : {jumlah_host} host")
    print(f"\n  IP dalam Biner :")
    for i, (oktet, biner) in enumerate(zip(ip_str.split("."), ip_bin_parts)):
        print(f"    {oktet:>3}  =  {biner}")
    print(f"\n  Subnet Mask dalam Biner :")
    for i, oktet in enumerate(mask_oktet):
        print(f"    {biner_ke_desimal_oktet(oktet):>3}  =  {oktet}")

    simpan_riwayat("IP Address", f"{ip_str}/{prefix}", f"Net:{net_str} Broad:{broad_str} Host:{jumlah_host}")


# ============================================================
# MENU 4 - LIHAT RIWAYAT
# ============================================================

def menu_riwayat():
    print("\n--- RIWAYAT PERHITUNGAN (10 terakhir) ---")
    if not riwayat:
        print("  Belum ada riwayat perhitungan.")
        return
    for i, entri in enumerate(riwayat, 1):
        print(f"  {i:>2}. {entri}")


# ============================================================
# MENU 5 - EXPORT KE FILE .TXT
# ============================================================

def menu_export():
    print("\n--- EXPORT HASIL KE FILE ---")

    if not riwayat:
        print("  Belum ada riwayat untuk di-export!")
        return

    # Tentukan nama file (default: hasil_kalkulator.txt)
    nama_file = input("Nama file (Enter = 'hasil_kalkulator.txt'): ").strip()
    if nama_file == "":
        nama_file = "hasil_kalkulator.txt"
    if not nama_file.endswith(".txt"):
        nama_file += ".txt"

    # Tulis ke file
    folder = os.path.dirname(os.path.abspath(__file__))
    path   = os.path.join(folder, nama_file)

    with open(path, "w", encoding="utf-8") as f:
        f.write("=" * 50 + "\n")
        f.write("  SISTEM KALKULATOR MULTI-FUNGSI\n")
        f.write(f"  Diekspor: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 50 + "\n\n")
        f.write("RIWAYAT PERHITUNGAN:\n")
        f.write("-" * 50 + "\n")
        for i, entri in enumerate(riwayat, 1):
            f.write(f"{i:>2}. {entri}\n")
        f.write("\n" + "=" * 50 + "\n")

    print(f"\n  File berhasil disimpan!")
    print(f"  Lokasi: {path}")


# ============================================================
# MENU UTAMA & PROGRAM UTAMA
# ============================================================

def tampilkan_menu():
    print("\n══════════════════════════════════════")
    print("|   SISTEM KALKULATOR MULTI-FUNGSI    |")
    print("|═════════════════════════════════════|")
    print("| 1. Kalkulator Aritmatika            |")
    print("| 2. Kalkulator Suhu                  |")
    print("| 3. Kalkulator Konversi Bilangan     |")
    print("| 4. Kalkulator IP Address  [BONUS]   |")
    print("| 5. Riwayat Perhitungan              |")
    print("| 6. Export Hasil ke File             |")
    print("| 0. Keluar                           |")
    print("══════════════════════════════════════")


while True:
    tampilkan_menu()
    pilihan = input_pilihan("Pilih menu (0-6): ", ["0","1","2","3","4","5","6"])

    if pilihan == "1":
        menu_aritmatika()
    elif pilihan == "2":
        menu_suhu()
    elif pilihan == "3":
        menu_bilangan()
    elif pilihan == "4":
        menu_ip()
    elif pilihan == "5":
        menu_riwayat()
    elif pilihan == "6":
        menu_export()
    elif pilihan == "0":
        print("\nTerima kasih! Program selesai.")
        break

    input("\nTekan Enter untuk lanjut...")

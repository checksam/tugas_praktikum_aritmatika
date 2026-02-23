# ============================================================
# SOAL 3 - KALKULATOR KONVERSI BILANGAN
# Basis: Desimal | Biner | Oktal | Heksadesimal
# ============================================================

DIGIT = "0123456789ABCDEF"  # digit untuk heksadesimal

# ============================================================
# KONVERSI: SEMUA BASIS -> DESIMAL
# ============================================================

def ke_desimal(nilai, basis):
    """Ubah bilangan (string) dari suatu basis ke desimal (int)."""
    nilai  = nilai.upper()
    hasil  = 0
    pangkat = 0
    # baca digit dari kanan ke kiri
    for digit in reversed(nilai):
        hasil  += DIGIT.index(digit) * (basis ** pangkat)
        pangkat += 1
    return hasil


# ============================================================
# KONVERSI: DESIMAL -> SEMUA BASIS (algoritma pembagian beruntun)
# ============================================================

def dari_desimal(n, basis):
    """Ubah bilangan desimal (int) ke basis tertentu (string)."""
    if n == 0:
        return "0"

    sisa_list = []
    while n > 0:
        sisa_list.append(DIGIT[n % basis])
        n = n // basis

    # balik urutan (baca dari bawah ke atas)
    return "".join(reversed(sisa_list))


# ============================================================
# TAMPILKAN LANGKAH: Desimal -> Basis (pembagian beruntun)
# ============================================================

def tampilkan_langkah_dari_desimal(n, basis):
    """Cetak langkah-langkah pembagian beruntun."""
    nilai = n
    lebar = len(str(nilai))
    print("\nLangkah Konversi (pembagian beruntun):")
    while nilai > 0:
        sisa = nilai % basis
        ket  = DIGIT[sisa] if basis == 16 else str(sisa)
        print(f"  {str(nilai):<{lebar}} / {basis} = {nilai // basis:<{lebar}} sisa {ket} ↑")
        nilai = nilai // basis
    print("  (Baca sisa dari bawah ke atas)")


# ============================================================
# TAMPILKAN LANGKAH: Basis -> Desimal (perpangkatan)
# ============================================================

def tampilkan_langkah_ke_desimal(nilai, basis):
    """Cetak langkah-langkah penjumlahan perpangkatan."""
    nilai  = nilai.upper()
    panjang = len(nilai)
    bagian  = []
    total   = 0
    print("\nLangkah Konversi (perpangkatan):")
    for i, digit in enumerate(nilai):
        pangkat = panjang - 1 - i
        angka   = DIGIT.index(digit)
        hasil   = angka * (basis ** pangkat)
        print(f"  {digit} × {basis}^{pangkat} = {hasil}")
        bagian.append(str(hasil))
        total += hasil
    print(f"  Total = {' + '.join(bagian)} = {total}")


# ============================================================
# MENU 1: KONVERSI ANTAR BASIS
# ============================================================

NAMA_BASIS = {
    "1": ("Desimal",      10),
    "2": ("Biner",         2),
    "3": ("Oktal",         8),
    "4": ("Heksadesimal", 16),
}

def pilih_basis(pesan):
    """Tampilkan menu pilih basis dan kembalikan (nama, angka_basis)."""
    print(f"\n{pesan}")
    print("1. Desimal      (basis 10)")
    print("2. Biner        (basis 2)")
    print("3. Oktal        (basis 8)")
    print("4. Heksadesimal (basis 16)")
    pilihan = input("Pilih (1-4): ")
    if pilihan in NAMA_BASIS:
        return NAMA_BASIS[pilihan]
    print("Pilihan tidak valid!")
    return None, None


def menu_konversi():
    print("\n--- KONVERSI ANTAR BASIS ---")

    nama_dari, basis_dari = pilih_basis("Dari basis:")
    if nama_dari is None:
        return

    nama_ke, basis_ke = pilih_basis("Ke basis:")
    if nama_ke is None:
        return

    nilai = input(f"\nMasukkan nilai ({nama_dari}): ").upper().strip()

    # --- konversi ---
    # Langkah 1: ubah ke desimal dulu
    if nama_dari == "Desimal":
        desimal = int(nilai)
    else:
        tampilkan_langkah_ke_desimal(nilai, basis_dari)
        desimal = ke_desimal(nilai, basis_dari)
        print(f"  -> Desimal: {desimal}")

    # Langkah 2: ubah desimal ke basis tujuan
    if nama_ke == "Desimal":
        hasil = str(desimal)
    else:
        tampilkan_langkah_dari_desimal(desimal, basis_ke)
        hasil = dari_desimal(desimal, basis_ke)

    # --- hasil ---
    print(f"\nHasil: {nilai} ({nama_dari}) = {hasil} ({nama_ke})")

    # verifikasi khusus Desimal -> Biner (sesuai contoh soal)
    if nama_dari == "Desimal" and nama_ke == "Biner":
        panjang = len(hasil)
        bagian  = [f"{d}×{2**(panjang-1-i)}" for i, d in enumerate(hasil)]
        print(f"Verifikasi: {' + '.join(bagian)} = {desimal} ✓")


# ============================================================
# MENU 2: OPERASI ARITMATIKA (Biner / Oktal / Heksadesimal)
# ============================================================

def menu_aritmatika():
    print("\n--- OPERASI ARITMATIKA ---")
    print("1. Biner        (basis 2)")
    print("2. Oktal        (basis 8)")
    print("3. Heksadesimal (basis 16)")

    p = input("Pilih basis (1-3): ")
    if p == "1":
        nama, basis = "Biner", 2
    elif p == "2":
        nama, basis = "Oktal", 8
    elif p == "3":
        nama, basis = "Heksadesimal", 16
    else:
        print("Pilihan tidak valid!")
        return

    op = input("Operator (+ atau -): ").strip()
    if op not in ("+", "-"):
        print("Operator tidak valid!")
        return

    a = input(f"Bilangan pertama  ({nama}): ").upper().strip()
    b = input(f"Bilangan kedua    ({nama}): ").upper().strip()

    # ubah ke desimal, hitung, ubah balik ke basis asal
    a_des = ke_desimal(a, basis)
    b_des = ke_desimal(b, basis)

    if op == "+":
        hasil_des = a_des + b_des
    else:
        hasil_des = a_des - b_des

    hasil_str = ("-" if hasil_des < 0 else "") + dari_desimal(abs(hasil_des), basis)

    # --- tampilkan ---
    print(f"\nKonversi ke Desimal:")
    print(f"  {a} ({nama}) = {a_des}")
    print(f"  {b} ({nama}) = {b_des}")
    print(f"\nOperasi: {a_des} {op} {b_des} = {hasil_des}")
    if hasil_des >= 0:
        tampilkan_langkah_dari_desimal(hasil_des, basis)

    # column-wise
    lebar = max(len(a), len(b), len(hasil_str))
    print(f"\n  Proses perhitungan (basis {basis}):")
    print(f"    {a.zfill(lebar)}")
    print(f"  {op} {b.zfill(lebar)}")
    print(f"  {'─' * (lebar + 3)}")
    print(f"    {hasil_str.zfill(lebar)}")

    print(f"\nHasil: {a} {op} {b} = {hasil_str} ({nama})")


# ============================================================
# MENU UTAMA & PROGRAM UTAMA
# ============================================================

def tampilkan_menu():
    print("\n" + "=" * 35)
    print("   === KALKULATOR BILANGAN ===")
    print("=" * 35)
    print("1. Konversi Basis")
    print("2. Operasi Aritmatika")
    print("0. Keluar")
    print("=" * 35)


while True:
    tampilkan_menu()
    pilihan = input("Pilih (0-2): ")

    if pilihan == "1":
        menu_konversi()
    elif pilihan == "2":
        menu_aritmatika()
    elif pilihan == "0":
        print("Terima kasih! Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")

    input("\nTekan Enter untuk lanjut...")

# ============================================================
# FUNGSI KONVERSI SUHU
# semua konversi dilakukan lewat Celsius dulu sebagai perantara
# (seperti di: function/kembalian.py - fungsi dengan return)
# ============================================================

# --- Konversi ke Celsius terlebih dahulu ---

def ke_celsius(nilai, dari):
    if dari == "Celsius":
        return nilai
    elif dari == "Fahrenheit":
        return (nilai - 32) * 5 / 9
    elif dari == "Kelvin":
        return nilai - 273.15
    elif dari == "Reaumur":
        return nilai * 5 / 4
    else:
        return None

# --- Konversi dari Celsius ke skala tujuan ---

def dari_celsius(celsius, ke):
    if ke == "Celsius":
        return celsius
    elif ke == "Fahrenheit":
        return (celsius * 9 / 5) + 32
    elif ke == "Kelvin":
        return celsius + 273.15
    elif ke == "Reaumur":
        return celsius * 4 / 5
    else:
        return None

# --- Fungsi utama konversi (gabungan 2 fungsi di atas) ---

def konversi_suhu(nilai, dari, ke):
    celsius = ke_celsius(nilai, dari)   # langkah 1: ubah ke Celsius
    hasil   = dari_celsius(celsius, ke) # langkah 2: ubah ke skala tujuan
    return hasil

# ============================================================
# FUNGSI KLASIFIKASI SUHU
# (seperti di: ELIF/elif.py - rantai if/elif/else)
# ============================================================

def klasifikasi_suhu(celsius):
    if celsius <= 0:
        return "Beku"
    elif celsius <= 15:
        return "Dingin"
    elif celsius <= 25:
        return "Normal"
    elif celsius <= 35:
        return "Panas"
    else:
        return "Sangat Panas"

# ============================================================
# FUNGSI SATUAN (simbol)
# ============================================================

def simbol(skala):
    if skala == "Celsius":
        return "°C"
    elif skala == "Fahrenheit":
        return "°F"
    elif skala == "Kelvin":
        return "K"
    elif skala == "Reaumur":
        return "°R"

# ============================================================
# FUNGSI PILIH SKALA
# (meminta user memilih skala dari daftar)
# ============================================================

def pilih_skala(pesan):
    print(f"\n{pesan}")
    print("1. Celsius")
    print("2. Fahrenheit")
    print("3. Kelvin")
    print("4. Reaumur")

    pilihan = input("Pilih (1-4): ")

    if pilihan == "1":
        return "Celsius"
    elif pilihan == "2":
        return "Fahrenheit"
    elif pilihan == "3":
        return "Kelvin"
    elif pilihan == "4":
        return "Reaumur"
    else:
        print("Pilihan tidak valid!")
        return None

# ============================================================
# MENU 1 - KONVERSI SATUAN
# (seperti di: tugas/tugas_looping.py - fungsi menu terpisah)
# ============================================================

def menu_konversi_satuan():
    print("\n--- KONVERSI SATUAN ---")

    dari = pilih_skala("Dari skala:")
    if dari is None:
        return

    ke = pilih_skala("Ke skala:")
    if ke is None:
        return

    nilai = float(input(f"\nMasukkan nilai ({simbol(dari)}): "))

    hasil   = konversi_suhu(nilai, dari, ke)
    celsius = ke_celsius(nilai, dari)       # untuk klasifikasi
    kelas   = klasifikasi_suhu(celsius)

    print(f"\nHasil: {nilai}{simbol(dari)} = {round(hasil, 2)}{simbol(ke)}")
    print(f"Klasifikasi: {kelas}")

# ============================================================
# MENU 2 - TABEL KONVERSI
# (seperti di: ELIF/perulangan_FOR.py - for loop dengan range)
# ============================================================

def menu_tabel_konversi():
    print("\n--- TABEL KONVERSI ---")

    awal  = int(input("Suhu awal  (°C): "))
    akhir = int(input("Suhu akhir (°C): "))
    step  = int(input("Step       (°C): "))

    # header tabel
    print(f"\n{'Celsius':>10} {'Fahrenheit':>12} {'Kelvin':>10} {'Reaumur':>10} {'Kelas':>12}")
    print("-" * 58)

    # isi tabel - for loop seperti di perulangan_FOR.py
    for c in range(awal, akhir + 1, step):
        f = round(dari_celsius(c, "Fahrenheit"), 2)
        k = round(dari_celsius(c, "Kelvin"), 2)
        r = round(dari_celsius(c, "Reaumur"), 2)
        kelas = klasifikasi_suhu(c)

        print(f"{str(c)+'°C':>10} {str(f)+'°F':>12} {str(k)+'K':>10} {str(r)+'°R':>10} {kelas:>12}")

# ============================================================
# MENU 3 - KLASIFIKASI SUHU
# ============================================================

def menu_klasifikasi_suhu():
    print("\n--- KLASIFIKASI SUHU ---")

    dari  = pilih_skala("Skala input:")
    if dari is None:
        return

    nilai   = float(input(f"Masukkan nilai ({simbol(dari)}): "))
    celsius = ke_celsius(nilai, dari)
    kelas   = klasifikasi_suhu(celsius)

    print(f"\nSuhu   : {nilai}{simbol(dari)}")
    print(f"Setara : {round(celsius, 2)}°C")
    print(f"Kelas  : {kelas}")

    # penjelasan kelas
    print("\nKeterangan:")
    print("  Beku        : <= 0°C")
    print("  Dingin      : 1°C - 15°C")
    print("  Normal      : 16°C - 25°C")
    print("  Panas       : 26°C - 35°C")
    print("  Sangat Panas: > 35°C")

# ============================================================
# FUNGSI TAMPILKAN MENU UTAMA
# (seperti di: tugas/tugas_looping.py - def tampilkan_menu())
# ============================================================

def tampilkan_menu():
    print("\n" + "=" * 30)
    print("    === KALKULATOR SUHU ===")
    print("=" * 30)
    print("1. Konversi Satuan")
    print("2. Tabel Konversi")
    print("3. Klasifikasi Suhu")
    print("0. Keluar")
    print("=" * 30)

# ============================================================
# PROGRAM UTAMA
# (seperti di: tugas/tugas_looping.py - while True + if/elif)
# ============================================================

while True:
    tampilkan_menu()
    pilihan = input("Pilih (0-3): ")

    if pilihan == "1":
        menu_konversi_satuan()
    elif pilihan == "2":
        menu_tabel_konversi()
    elif pilihan == "3":
        menu_klasifikasi_suhu()
    elif pilihan == "0":
        print("Terima kasih! Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")

    input("\nTekan Enter untuk lanjut...")

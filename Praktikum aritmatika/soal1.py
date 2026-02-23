import math

# ============================================================
# FUNGSI OPERASI DASAR
# (seperti di: function/kembalian.py - fungsi dengan return)
# ============================================================

def tambah(a, b):
    hasil = a + b
    return hasil

def kurang(a, b):
    hasil = a - b
    return hasil

def kali(a, b):
    hasil = a * b
    return hasil

def bagi(a, b):
    # penanganan pembagian nol
    # (seperti di: tugas/tugas_ELIF.PY - if b == 0)
    if b == 0:
        return "Error: tidak bisa bagi dengan nol!"
    hasil = a / b
    return hasil

def pangkat(a, b):
    hasil = a ** b
    return hasil

def modulo(a, b):
    if b == 0:
        return "Error: tidak bisa modulo dengan nol!"
    hasil = a % b
    return hasil

def akar_kuadrat(a):
    if a < 0:
        return "Error: tidak bisa akar kuadrat bilangan negatif!"
    hasil = math.sqrt(a)
    return hasil

# ============================================================
# FUNGSI OPERASI ILMIAH
# (seperti di: function/def.py - fungsi dengan argumen)
# ============================================================

def sinus(a):
    # input dalam derajat, diubah ke radian dulu
    hasil = math.sin(math.radians(a))
    return hasil

def cosinus(a):
    hasil = math.cos(math.radians(a))
    return hasil

def tangen(a):
    hasil = math.tan(math.radians(a))
    return hasil

def logaritma(a):
    if a <= 0:
        return "Error: log hanya untuk bilangan positif!"
    hasil = math.log10(a)
    return hasil

def ln(a):
    if a <= 0:
        return "Error: ln hanya untuk bilangan positif!"
    hasil = math.log(a)
    return hasil

# ============================================================
# FUNGSI EKSPRESI BERANTAI
# (pakai eval - Python sudah tahu urutan prioritas operator)
# ============================================================

def hitung_ekspresi(ekspresi):
    # ganti ^ dengan ** supaya Python mengerti pangkat
    ekspresi = ekspresi.replace("^", "**")
    try:
        hasil = eval(ekspresi)
        return hasil
    except ZeroDivisionError:
        return "Error: tidak bisa bagi dengan nol!"
    except:
        return "Error: ekspresi tidak valid!"

# ============================================================
# FUNGSI MENU
# (seperti di: tugas/tugas_looping.py - def tampilkan_menu())
# ============================================================

def tampilkan_menu():
    print("=" * 30)
    print("  === KALKULATOR ARITMATIKA ===")
    print("=" * 30)
    print("1. Operasi Dasar")
    print("2. Operasi Ilmiah")
    print("3. Ekspresi Berantai")
    print("0. Keluar")
    print("=" * 30)

# ============================================================
# FUNGSI OPERASI DASAR
# (seperti di: ELIF/elif.py - rantai if/elif/else)
# ============================================================

def menu_operasi_dasar():
    print("\n--- OPERASI DASAR ---")
    print("Pilih operator: +  -  *  /  ^  %  sqrt")

    op = input("Operator: ")

    # khusus akar kuadrat hanya butuh 1 angka
    if op == "sqrt" or op == "√":
        a = float(input("Masukkan angka: "))
        hasil = akar_kuadrat(a)
        print(f"Hasil: sqrt({a}) = {hasil}")
        return

    # operasi lainnya butuh 2 angka
    a = float(input("Angka 1: "))
    b = float(input("Angka 2: "))

    if op == "+":
        hasil = tambah(a, b)
        print(f"Hasil: {a} + {b} = {hasil}")
    elif op == "-":
        hasil = kurang(a, b)
        print(f"Hasil: {a} - {b} = {hasil}")
    elif op == "*":
        hasil = kali(a, b)
        print(f"Hasil: {a} * {b} = {hasil}")
    elif op == "/":
        hasil = bagi(a, b)
        print(f"Hasil: {a} / {b} = {hasil}")
    elif op == "^":
        hasil = pangkat(a, b)
        print(f"Hasil: {a} ^ {b} = {hasil}")
    elif op == "%":
        hasil = modulo(a, b)
        print(f"Hasil: {a} % {b} = {hasil}")
    else:
        print("Operator tidak dikenal!")

# ============================================================
# FUNGSI OPERASI ILMIAH
# (seperti di: function/argument.py - fungsi dengan argumen)
# ============================================================

def menu_operasi_ilmiah():
    print("\n--- OPERASI ILMIAH ---")
    print("Pilih fungsi: sin  cos  tan  log  ln")

    fungsi = input("Fungsi: ")
    a = float(input("Masukkan angka: "))

    if fungsi == "sin":
        hasil = sinus(a)
        print(f"Hasil: sin({a}) = {hasil}")
    elif fungsi == "cos":
        hasil = cosinus(a)
        print(f"Hasil: cos({a}) = {hasil}")
    elif fungsi == "tan":
        hasil = tangen(a)
        print(f"Hasil: tan({a}) = {hasil}")
    elif fungsi == "log":
        hasil = logaritma(a)
        print(f"Hasil: log({a}) = {hasil}")
    elif fungsi == "ln":
        hasil = ln(a)
        print(f"Hasil: ln({a}) = {hasil}")
    else:
        print("Fungsi tidak dikenal!")

# ============================================================
# FUNGSI EKSPRESI BERANTAI
# ============================================================

def menu_ekspresi_berantai():
    print("\n--- EKSPRESI BERANTAI ---")
    print("Operator: + - * / ^ %")
    print("Contoh  : 5 + 3 * 2 - 4 / 2")

    ekspresi = input("Ekspresi: ")
    hasil = hitung_ekspresi(ekspresi)
    print(f"Hasil: {ekspresi} = {hasil}")

# ============================================================
# PROGRAM UTAMA
# (seperti di: tugas/tugas_looping.py - while True dengan if/elif)
# ============================================================

while True:
    tampilkan_menu()
    pilihan = input("Pilih menu (0-3): ")

    if pilihan == "1":
        menu_operasi_dasar()
    elif pilihan == "2":
        menu_operasi_ilmiah()
    elif pilihan == "3":
        menu_ekspresi_berantai()
    elif pilihan == "0":
        print("Terima kasih! Program selesai.")
        break
    else:
        print("Pilihan tidak valid!")

    input("\nTekan Enter untuk lanjut...")

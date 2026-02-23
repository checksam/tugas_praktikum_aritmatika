from . import Operasi

DB_NAME = "Data.txt"
TEMPLATE = {
    "pk":"xxxxxxxxxxx",
    "date_ADD":"yyyy-mm-dd",
    "judul":255*"",
    "penulis":255*"",
    "tahun":"yyyy"
}

def init_console():
    try:
        with open(DB_NAME,"r") as file:
            print("Database trsedia,init done")
    except:
        print("Database tidak ditemukan, silahkan membuat Database Baru")
        Operasi.create_first_data()
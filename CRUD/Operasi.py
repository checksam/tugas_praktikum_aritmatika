from time import time 
from . import Database
from .Util import random_string
import time
import os

def delete(no_buku):
    try:
        with open(Database.DB_NAME,'r') as file:
            counter = 0

            while(true):
                content = file.readline()
                if len(content)==0:
                    break
                elif counter == no_buku - 1:
                    pass
                else:
                    with open("data_tempt.txt",'a',encoding="utf-8") as temp_file:
                        temp_file.write(content)
                counter += 1
    except:
        print("Database error")
    os.rename("Data_temp.txt",Database.DB_NAME)


def update(no_buku,pk,data_add,tahun,judul,penulis):
    data = Database.TEMPLATE.copy()
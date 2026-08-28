# 1-masala
# with open("fayl.txt","w") as f:
#     f.write("assalomu aleykum")
import os
from os import readlink
from pathlib import Path
from sys import path

# 2-masala
# with open("fayl.txt","w") as f:
#     f.write(input("matn yozin: "))

# 3-masala
# name=input("file nomi: ")
# if not name.endswith(".txt"):
#     name=f"{name}.txt"
# valyu=input("file ichiga malumot kiriting: ")
# with open(name,"w") as file:
#     file.write(valyu)


# 4-masala
# with open("wfghc.txt","r") as file:
#     print(file.read())

# 5-masala
# with open("wfghc.txt","r") as file:
#     print(file.readline())


# 6-masala
# with open("wfghc.txt","r") as file:
#     print(file.read(10))

# 7-masala
# with open("wfghc.txt","r") as file:
#     file.seek(15)
#     print(file.read())

# 8-masala
# file_path=Path(input("nom kiriting: "))
# if file_path.exists():
#     print(file_path)
# else:
#     print("bunaqa fayl mavjud emas")



# 9-masala
# file_path=Path(f"C:/Intel")
# if not file_path.exists():
#     print("mavjud emas")
# elif file_path.is_file():
#     print("mavjud file")
# else:
#     print("mavjud papka")


# 10-masala
# file_path=Path(f"C:/users")
# file = os.listdir(file_path)
# for element in file:
#     print(element)
#
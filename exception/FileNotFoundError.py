path = "cok.txt"
try:
    my_file = open(path, "r")
    print(my_file.read())
    my_file.close()
except FileNotFoundError:
    print("File tidak ditemukan")
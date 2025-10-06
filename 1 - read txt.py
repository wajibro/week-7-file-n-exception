path = "test.txt"
my_file = open(path, "r") # ===> r untuk mode read
content = my_file.read() # parameter digunakan untuk jumlah char
print(content)
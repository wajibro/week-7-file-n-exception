path = "cihuy.txt"
file_write = open(path, "w") # w for write
print("cihuyyyy", file = file_write)

file_read = open(path, "r")
print(file_read.read())

# write used to create new file if it doesn't exist
# if we use write again, it will add new line instead of replace entire file
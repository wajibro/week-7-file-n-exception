path = "test.txt"
my_file = open(path, "r") # r for read
def searchline(x):
    for i in range(x):
        y = my_file.readline() # seek line with increament method

    my_file.seek(0) # reset seek line
    return y

print(input(searchline(2)))
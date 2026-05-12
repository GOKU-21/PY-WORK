# f = open ("demo.txt", "r")
# data= f.read()
# print(data)
# f.close()

with open("sample.txt", "w") as f:
    f.write("Hello, this is a sample file.\nThis file is used for demonstrating file handling in Python.\n")
    f.write("We can write multiple lines to the file using the write() method.\n")

# with open("sample.txt", "r") as f:
#     data = f.read()
#     print(data)
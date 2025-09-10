# # Open file in read mode
# file = open("example.txt", "r")

# # Read entire file
# content = file.read()
# print(content)

# # Read line by line
# file.seek(0)  # Go back to start
# for line in file:
#     print(line.strip())  # remove extra newline

# file.close()
# Open file in write mode
file = open("example.txt", "r",)
content = file.read()
print(content)
file.write("Hello, world!\n")
file.write("This is Python file handling.\n")
content = file.read()
print(content)
file.close()


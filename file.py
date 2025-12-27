# Reading a binary file (image)
with open("flo1.jpg", mode="rb") as f:
    data = f.read()

# Writing binary data to another file (copy image)
with open("flo2.jpg", mode="wb") as f:
    f.write(data)

# Creating a new text file (fails if file exists)
with open("poem2.txt", mode="x") as f:
    f.write("Like a star")

# Appending text to an existing file
with open("poem1.txt", mode="a") as f:
    f.write("How I wonder what u r")

print("File written")

# Writing (overwrite file content)
with open("poem1.txt", mode="w") as f:
    f.write("Up above the world so high")

print("File written")

# Writing again (overwrite file content)
with open("poem1.txt", mode="w") as f:
    f.write("How I wonder what u r")


with open("flo1.jpg", mode="rb") as f, open("flo3.jpg", mode="wb") as g:
    data = f.read()
    g.write(data)
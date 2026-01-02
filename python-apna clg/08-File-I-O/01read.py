# File I/O
# Python can be used to perform operations on a file.
# read & write data

# Types of all files
# Text Files -> .txt, .docx, .log etc...
# Binary Files -> .mp4, .mov, .png, .jpeg etc...

# r"C:\Users\Admin\Desktop\python\08-File-I-O\demo.txt"

# With the r, Python treats backslashes literally and doesn’t try to interpret them as escape sequences.
# So \n won’t become a newline, it will just stay as \n.

# witout r => r"C:\\Users\\Admin\\Desktop\\python\\08-File-I-O\\demo.txt"

# Without r: you must write \\ for Windows paths.
# With r: you can write just \ and Python won’t misinterpret it.

f = open("demo.txt", "r")
# data = f.read() 
# print(data)
# print(type(data))

# char = f.read(5)   # give 5 character
# print(char)

line1 = f.readline()
print(line1)

line2 = f.readline()
print(line2)

f.close()

# "r" -> open for reading (default)
# "w" -> open for writing, truncating the file first, overwrite
# "x" -> create a new file and open it for writing
# "a" -> open for writing, appending to the end of the file if it exists
# "b" -> binary mode
# "t" -> text mode(default)
# "+" -> open a disk file for updating (reading and writing)

# if we read file and after that oce againg try so we only print blank space in output
# bcoz that first read so only read blank space
# if file not exists then file will create and then write or append

# f = open("demo.txt", "w")

# f.write(" i ma aditya patel")

# f.close()

# f = open("demo.txt", "a")

# f.write("\nbadha ne jay mataji")

# f.close()

 # r+ overwrite on start and what content you write 
# only those text write other text as it is

f = open("demo.txt", "r+")
f.write("abc")         # pointer start form start
print(f.read())       # start from where abc end
f.close()


# if we open at w+ then file erase and then write and read
# if we try to first read then not print anything

# if we open at a+ thenfile append text in old text
# if we try to first read then not print anything
# pointer is in the end of text
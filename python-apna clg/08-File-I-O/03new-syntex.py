# In this syntex not need to close
# with automatically close file

with open("demo.txt", "r") as f:  # alias as name
    data = f.read()
    print(data)

with open("demo.txt", "w") as f:
    f.write("new data")
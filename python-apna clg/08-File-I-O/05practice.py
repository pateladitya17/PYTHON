with open("practice.txt", "w") as f:
    f.write("hi everone\njay mataji badha ne\nmaja ma chho ne badha")
    f.write("python shikhvu hoy to aavo badha\njay ambe")


with open("practice.txt", "r") as f:
    data = f.read()

new_data = data.replace("badha", "tame")
print(new_data)

with open("practice.txt", "w") as f:
    f.write(new_data)

# wrod exists in file
def check_word():
    word = "maja"
    with open("practice.txt", "r") as f:
        data = f.read()
        if(data.find(word) != -1):   # if(word in data)
            print("found")
        else:
            print("not found")

check_word()


# word in  which line
def check_line():
    word = "maja"
    data = True
    line_no = 1
    with open("practice.txt", "r") as f:
        while data:
            data = f.readline()
            if(word in data):
                print(line_no)
                return
            line_no += 1
    
    print(-1)

check_line()
# Break
# used to terminate the loop when encountered

i = 1
while i <=5:
    print(i)
    if(i == 3):
        break
    i += 1

# Continue
# terminates execution in the current iteration & continues execution of the loop

j = 5
while j >= 1:
    if( j == 3 ):
        j-=1
        continue
    print(j)
    j-=1

# print odd number

k = 1
while k <= 10 :
    if(k%2 == 0):
        k += 1
        continue
    print(k)
    k += 1
import random

is_pass = True
cntr = 0
while is_pass==True and cntr < 100:
# while is_pass == True :

    cntr +=1
    num = random.randint(1, 1000)
    print (num)
    if num ==5:
        is_pass = False

print (f"the value of cntr is {cntr}")
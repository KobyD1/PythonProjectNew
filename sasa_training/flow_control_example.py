for i in range(10):  # default number is 0
    sum = i + 5
    print(f"the vslue of i is {i} , sum is {sum}")

print(sum)

for i in range(2, 10):  # first number = start , second number = end
    sum = i + 5
    print(f"the vslue of i is {i} , sum is {sum}")

for i in range(2, 10, 3):  # first number = start , second number = end , third number = step
    sum = i + 5
    print(f"the vslue of i is {i} , sum is {sum}")


# conditions by IF
num_1 = 11
if (num_1 > 4):
    print("the value of num_1 is 5")

if (num_1 >10 ):
    print("the value of num_1 is 10")

else:
    print("the value of num_1 is not 5")

num_2 = 12
if (num_2 > 5):
    print("the value of num_2 is more than  5")
elif (num_2 >7 ):
    print("the value of num_2 is more than 7")
else:
    print("the value did not found  ")


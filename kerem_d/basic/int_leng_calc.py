num_1 = input ("please define int number")

index_zero = num_1.index("0")
if num_1.count("-")>0:
    print ("Negative number found")
    num_2 = num_1.replace("-","")
    len = len(num_2)




if "." in num_1:
    index = num_1.index(".")
    num_2 = num_1[:index]
    len = len(num_2)


if index_zero == 0:
    index = num_1.index("0")
    num_2 = num_1[index+1:]
    len = len(num_2)


else:
    num_as_str = str(num_1)
    len = len(num_as_str)
print (len)

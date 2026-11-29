num_1 = input ("please define int number")
if num_1.count("-")>0:
    print ("Negative number found")
    num_2 = num_1.replace("-","")
    num_as_str = str(num_2)
    len = len(num_as_str)


else:
    num_as_str = str(num_1)
    len = len(num_as_str)
print (len)

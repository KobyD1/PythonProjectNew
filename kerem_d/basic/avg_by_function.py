def num_parser(num):
    print (f"analyze for {num}")
    if num.isnumeric():
        num_as_int = int(num)

        print (f"num_as_int: {num_as_int}")
        return num_as_int

    elif "-" in num:
        num= num.replace("-","")
        num_as_int = int(num)
        return num_as_int
    else:
        num_as_float = float(num)
        num_as_float = round(num_as_float)
        return num_as_float




num_1 = "123"
num_2 = "-456"
num_3 = "125.343"

num_1_new = num_parser(num_1)
num_2_new = num_parser(num_2)
num_3_new = num_parser(num_3)
avg = (num_1_new + num_2_new + num_3_new)/3
print (avg)
print ("test end")
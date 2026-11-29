
full_name = "Leo Messi"
index = full_name.index(" ")
full_name.count("s")
first_name = full_name[0:index]   # auto set to 0
first_name_a = full_name[:index]
full_name_legth  = len(full_name)
last_name = full_name[index+1:full_name_legth]
last_name = full_name[index+1:]  # auto set to string length
last_name_a = full_name[0:-3]
demo = "dsdsd"
price = "123"
is_lower = full_name.islower()# slicing VS the length of the string


price = "128$"
price_new =price.replace("$", "ILS")
print (price_new)
print ("test end")
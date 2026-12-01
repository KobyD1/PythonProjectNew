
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
price_int = price.replace("$", "")
price_int_update = int(price_int)
price_new = price_int_update -8
price_new =price.replace("$","ILS")
print (price_new)


text = "The price is 28ILS including tax"
index_start = text.index("is")
index_end = text.index("ILS")
price_text = text [index_start:index_end]
price_text_int = int("28")
last_price = price_text_int+4

# add 2 prices with $
price_1 = "28$"
price_2 = "12$"
new_price_1 = price_1.replace("$","")
new_price_2 = price_2.replace("$","")
finaly_price = int(new_price_1)+int(new_price_2)
print ("the final price is ",finaly_price,"$")
print (f"the final price is {finaly_price}$")

example = "The price is 28$ including tax"
exmaple_splited = example.split(" ")
price_by_split = exmaple_splited[3]
print (price_by_split)
print ("test end")
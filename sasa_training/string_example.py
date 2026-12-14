full_name = "Leo Messi"
index = full_name.index(" ")
l = len(full_name)

# slicing examples
first_name = full_name[0:index]
first_name = full_name[:index]

last_name = full_name[index + 1:l]
last_name = full_name[index + 1:]

random_name = full_name[0:-2]

last_name = last_name.strip()

price = "28$"
tax = 15
price = price.replace("$", "")
price_as_int = int(price)  # casting example - converting between types
new_price = price_as_int + 12
new_price_final = new_price, "$"
new_price_final = f" the new price is {new_price}$ "
print(new_price_final)
# first training
# please make any math action over price

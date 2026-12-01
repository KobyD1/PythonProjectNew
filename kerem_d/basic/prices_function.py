price_1 = "28$"
price_2 = "30$"
price_3 = "40$"

# for each price make any math action (add 5) by function
# create list with the new numbers
def prices_plus(price):
    if "$" in price:
        price = price.replace("$", "")
        price_int = int(price)
        new_price = price_int + 5
        return new_price

new= []
price_1 = "28$"
price_2 = "30$"
price_3 = "40$"
new_3 = prices_plus(price_3)
new_2 = prices_plus(price_2)
new_1 = prices_plus(price_1)
new.append(new_1)
new.append(new_2)
new.append(new_3)

print ("end test ")


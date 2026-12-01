dates = ["2023-01-01", "2023-01-02", "2023-12-03", "2023-01-25", "2023-02-03", "2023-01-22"]

# return the total commision accordfing if it is in Jan it will be 1 $
# other it will be 0$
dates = ["2023-01-01", "2023-01-02", "2023-12-03", "2023-01-25", "2023-02-03", "2023-01-22"]
def phy_calc(date):
    if "-01-" in date:
         print("1$")
         return 2
    else:
         print("0$")
         return 0
sum = 0
for date in dates:
   num =  phy_calc(date)
   sum = sum + num


print (f"total commision is {sum}$")



dates = ["2023-01-01", "2023-01-02", "2023-12-03", "2023-01-25", "2023-02-03", "2023-01-22"]
def salary():
    c = 0
    for date in dates:
        if "01" in date[5:7]:
            print("1$ added")
            c=c+1
        else:
            print("0$ added")
    print(c)
salary()

# loop example
# go over all number
# demo
# for loop
for i in range (1,10,1):
    i = i *2
    if i > 6 :
        continue
    print (i)
    print ("Hello Wolrd")

for j in range (1,10,2):
    pass
# while example

number = 0
is_pass= True
cntr = 10
while is_pass and cntr > 0:
    print (number)
    number+= 1
    cntr -= 1

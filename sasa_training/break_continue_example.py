numbers = [12,34,-45,104,67,-45,0,-78,99,90]
sum_positive = 0
sum_negative = 0
for number in numbers:
    if number == 0:
        break      # case of break the loop stopped

    if number > 100:
        continue    # casew of continue - the loop will go to the next interaction of loop

    if number > 0:
        sum_positive += number

    else:
        sum_negative += number

print (f"the summery of positive numbers is ,{sum_positive}, the summery of negative number is {sum_negative}")
# 1. we have 3 numbers - calculate by functin the summery of all combinations of 2 numbers
# 1.1 if the summery os less than 10 add 10 to summery
# 3,4,9
# 2. getting 2 cities analyze for city
#     2.1 if contains "-"
#     2.2 the length of the city
#  find what is the longest city
# city_1 = "Haifa"
# city_2 = "Tel-Aviv"

def calculate_sum (num_1, num_2):
    result= num_1+num_2
    print (result)
    if result<0:
        result = result+10
    return result

value_1 = 2
value_2 = 4
value_3 = 8


calculate_sum(value_1,value_2)
sum_2 = calculate_sum(value_1,value_3)
sum_3= calculate_sum(value_2,value_3)

sum_total = sum_2 + sum_3
print (sum_total)





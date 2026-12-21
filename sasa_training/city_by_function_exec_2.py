def city_with_dash(city_1, city_2):
    if ("-" in city_1):
        print (city_1)
    if("-" in city_2):
        print (city_2)

def city_len(city_1, city_2):
    if len(city_1) > len(city_2):
        print (city_1)
    else:
        print (city_2)

def get_city_details(city):
    if ("-" in city):
        print (city)
    l= len(city)
    return l


# main part
city_1 = "Haifa"
city_2 = "Tel-Aviv"
city_with_dash(city_1, city_2)
city_len(city_1, city_2)
# other option
len_1 = get_city_details(city_1)
len_2 = get_city_details(city_2)
if (len_1 > len_2):
    print (city_1)
else:
    print (city_2)
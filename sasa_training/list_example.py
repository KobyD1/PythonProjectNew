cities = ["Rome","London","Pocket","Tokyo","Jerusalem"]
max_len= 0
for city in cities:
    print (city)
    l = len(city)

    if l > max_len:
        max_len = l
        print (f"city found the city is {city}")

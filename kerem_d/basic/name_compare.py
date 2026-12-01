def check_name(name_1, name_2):
    last_name_1 = name_1.split()[-1]
    last_name_2 = name_2.split()[-1]
    if last_name_1 == last_name_2:
        print("same last name")
    else:
        print("different last name")

def get_family_name(full_name):
    names = full_name.split()
    family_name = names[-1]
    return family_name

name_1 = "Noa Halabi"
name_2 = "Danial Halabi"
check_name(name_1, name_2)
family_1 = get_family_name(name_1)
family_2 = get_family_name(name_2)
if family_1 == family_2:
    print("same family name")
else:
    print("different family name")

def names_split(name):
    names = name.split(" ")
    return names

name_1 = "Noa Halabi"
name_2 = "Daniel Halabi"
names_1 = names_split(name_1)
names_2 = names_split(name_2)
print(names_1)
print(names_2)

if names_1[1] == names_2[1]:
    print("Noa and Dani have the same last name")
else:
    print("Noa and Dani have different last name")
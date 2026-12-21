
# person1 = Leo Messi
# person2 = Alon Harazi

#1. getting 2 persons details from DB
#2.  for each person get the age
# analyze the avarage age
def add_numbers():
    num_1 = 5
    num_2 = 3
    print (num_1 + num_2)

def get_person_age(person_from_db):
    person_splited = person_from_db.split(",")
    age = person_splited[1]
    return age

def get_person_details(person):
    print (person)
    text_from_db = ""
    if "1" in person:
        text_from_db = "Leo Messi,34"

    elif "2" in person:
        text_from_db = "Alon Harazi,45"

    else:
        print ("not found")

    return text_from_db

# main part

add_numbers()
add_numbers()
db_1 = get_person_details("person_1")
db_2 = get_person_details("person_2")
get_person_details("person_3")
age_1 = get_person_age(db_1)
age_2 = get_person_age(db_2)


print ("test end")



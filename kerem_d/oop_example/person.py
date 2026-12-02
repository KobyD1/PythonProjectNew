class Person:

    def __init__(self, is_female, age, name):
        self.is_female = is_female
        self.age = age
        self.name = name


    def get_tax_data(self,salary):
        tax = salary *18/100
        print (f"the tax  is {tax}$")
        return tax

    def get_private_name(self,name):
        names  = name.split(" ")
        private_name = names[0]
        return private_name

    # def __init__(self,is_female,age,name):
    #     self.is_female = is_female
    #     self.age = age
    #     self.name = name

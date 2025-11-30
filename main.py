class Parrot:
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age
Blu = Parrot("Blu", 10)
Woo = Parrot("Woo", 15)
print("Blu is a species of {}".format(Blu.species))
print("Woo is also of species {}".format(Woo.species))

print("The name of the Blu is {} and its age is {}.".format(Blu.name , Blu.age))
print("The name of Woo is {} and its age is {}.".format(Woo.name , Woo.age))

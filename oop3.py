#Principles of OOP
# These are the rules that we always adhere to and how we operate eg
# Abstraction refers to the ability for a class to ignore destractions
class Bank():
    # pass is used to ignore about the deatils of the class and that is what we call abstract
    pass 

# Inheritence; ability by a sub class to take one or more proprties and methods of a parent/ super class
class Animal():
    name = "cat"
    color = "black"
# we have achieved inheritence by call the class animal in ()
class Dog(Animal):
    owner = "Phionah"
# A child class inherites from a master class or parent class
# A dog is a sub class or child class or derived class
Dog.name = "Georgina"
Dog.color = "brown"
class Donkey(Dog):
    location = "Masaka"

Donkey.name = "Napolean"
Donkey.color = "white"

# Encapsulation is the ability of the things in this world to control some information/ control access to information
class Flower():
    name = 'rose'
    __color = 'red'  # 2 underscores make the property protected
    price = '1000'
    origin = 'Uganda'

# Polymorphism is the ability of an object / something to take many forms hence it can not be dependable and we use parethesis() and a plus+
print(Flower.name + 'is a flower')

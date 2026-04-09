# OOP is object oriented programming(paradigm) is a way of writing computer instructions based on real life objects/things.
# Building blocks of oop are classes, objects,attributes and methods
# An object is an instance of a class
# A class is a blueprint/original copy of all objects. eg suburu is a car the 
# To determine which class the object belongs to use "is a"
# To create a class in py we use the word "class"
# the class name should start with a capital letter that is a syntax
# Class names are always identified in singular
class Animal():# an example abstract class animal
    pass # to momentarily ignore something
class Woman():
    name = "Phionah"
    age = 21
    hieght = 6.7
    weight = 68
    job = "full stack developer"
    # these are attributes, properties, features, characteristics 
# A portition or fullfillment of an object is what we call an object
# all the above are an object
class Lake():
    name = "Victoria"
    location = "Entebbe"
    inhabitants = "fish"

#A paradigm is a way of doing things were they are based on real world things eg how Baganda cook food, 
# Principles of OOP
#oop is a programming way of how we real things based on real world senarials
#One or more values create an object.
Lake.name = "Albert" # the lake is assigned to another name so it has two names
print(Lake.name)
#we use a dot . operator to get the value or property of an object
print(Lake.location)
class Car():
    color = "black"
    name = "G-wagon"
    model = "2026"
    #method of the class car
    def sound():
        return "This car vrooms"


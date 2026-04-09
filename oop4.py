class Food:
    def __init__(self, fname, fprice, fcalories, fquantities, ftype):
        # The first parameter is the bridge btn the class and the object. It is used to access the attributes
        # writing this is the same as saying self.price = matooke
        # fname now replaces the property
        self.name = fname
        self.price = fprice 
        self.calories = fcalories
        self.quantities = fquantities
        self.type = ftype

matooke = Food("matooke", 1000, 500, 10, "starch")
food2 = Food("peas", 500, 200, 5, "vegetable")

class Drink:
    def __init__(drink, dname, dprice, dcalories, dquantities, dtype):
        drink.name = dname
        drink.price = dprice
        drink.calories = dcalories
        drink.quantity = dquantities
        drink.type = dtype

drink1 = Drink("fanta", 1000, 500, 10, "soda")

class Animal:
    def __init__(self, name, color, age, owner, breed):
        self.name = name
        self.color = color
        self.age = age
        self.owner = owner
        self.breed = breed

animal1 = Animal("cat", "grey", 2, "John", "Persian")
animal2 = Animal("cat", "brown", 5 "Mary", "german shepherd")
animal3 = Animal("sheep", "white", "3", "Peter", "dorper")

class Dog():
    name = "blacky"
    color = "black"
    age = "5"
    owner = "john"
    breed = "German shepherd"
dog1 = Dog()
dog1.name = "Spot"


'''
Using dynamic classes, identify atleast seven classes with atleast seven properties 
and create atleast four objects of each class
'''




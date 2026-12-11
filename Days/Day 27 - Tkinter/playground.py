def add(*args):
    # args is a tuple of the input variables
    somma = 0
    for arg in args:
        somma += arg
    return somma

print(add(1,2,3,4,7))

# To create Unlimited key word arguments
def calculate(**kwargs):
    # kwargs is a dictionary of the input variables
    print(kwargs)


calculate(add=3, multiply=5)

class Car:
    def __init__(self, **kw):
        self.make = kw.get("name") 
        # I could also write self.make = kw["name"], but it raise an error if this variable was not specified in input
        self.model = kw.get("model")
        self.colour = kw.get("colour")


my_car = Car(make = "Nissan")
print(my_car.model)

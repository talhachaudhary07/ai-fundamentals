from dataclasses import asdict, dataclass, field
from turtle import width


@dataclass  # has build in __init__ constructor, __repr__ to display, __eq__equal checker
class Product:
    name: str
    price: float
    # defaults are given at last cuz non default args cant follow args having defaults
    quantity: int = 0


product = Product("Laptop", 999.99, 2)
product1 = Product("Laptop", 999.99, 2)

print(product)  # if we do this is normal class it will return the class object but here cuz of __repr__ it will dsiplay the result(passed values)
print(product.name)
print(product.price)
print(product.quantity)
print(product == product1)  # compares it automatically cuz of __eq__  i can also do comparing and sorting it put dataclass(order=True) it will sort in based on the first object instance if tied then second i can also compare two objects


@dataclass
class student:
    name: str
    # what this does is make a new list for every instance other it will keep appending the same list for every instance
    courses: list[str] = field(default_factory=list)


s1 = student("talha")
s2 = student("raza")

s1.courses.append("python")

print(s1)
print(s2)


@dataclass
class student1:
    name: str
    # what this does is make a new dict for every instance other it will keep appending the same dict for every instance
    courses: dict[str, str] = field(default_factory=dict)


s1 = student1("talha")
s2 = student1("raza")

s1.courses["course"] = "Python"

print(s1)
print(s2)

# same is for list


@dataclass(frozen=True)
class stud():
    name: str
    age: int


# when frozen is used we can only give data we cant change it after words,used when we dont need our data to be changed
s1 = stud("talha", 19)
print(asdict(s1))  # will rep as key value pair

# s1.age=20


@dataclass
class login():
    name: str
    password: str = field(repr=False)  # removes it from the __repr__


s1 = login("talha", "hbdhbe")
print(s1)


# we use __post_init__when we want something to run automatically after creation of an object

print("end")


@dataclass
class area():
    length: int
    width: int

    def __post_init__(self):
        print(self.length*self.width)    #even if we dont print it will run automatically


ar = area(2, 2)

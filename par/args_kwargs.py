
def sum(*args):
    total = 0
    for arg in args:
        total += arg

    return total


# can take args if nothings is given takes 0 stores in tuple
print(sum(1, 2, 3, 4))


def student(**kwargs):
    for kw in kwargs.values():
        print(kw)
        print("end values")
    for kw, val in kwargs.items():
        print(kw, val)
        print("end values")


student(name="talha", age=18)
print("end")


def display(*args):
    print(args[0])
    print(args[1])


display('talha', 1, 62)
print("end")


def shipping_label(*args, **kwargs):

    for arg in args:
        print(arg)
    for kw in kwargs.values():
        print(kw)


shipping_label("Talha", "Raza", Address="faisal town ")

print("end")


def shipping_label_1(first_name, last_name, *args, **kwargs):
    print(first_name)
    print(last_name)

    print(args)  #if we want to print everything
    print(kwargs)


shipping_label_1(
    "Talha",
    "Raza",
    "Extra line 1",
    "Extra line 2",
    address="Faisal Town",
    city="Lahore"
)

# lamba is just a function in a single line


from functools import reduce
from unicodedata import name


def add(a, b):
    return a+b


result = add(1, 2)
print(result)

print("end")
# this could be done as


add_1 = (lambda x, y: x+y)


result = add_1(1, 2)
print(result)

print("end")
# map function only works with iterable object

num = [1, 2, 3, 4]

result = list(map(lambda x: x**x, num))

# what it does it lambda takes number from the iterable object num and store it in a list
print(result)
print("end")

name = "ali"

result = map(str.upper, name)

# what it does it lambda takes number from the iterable object num and store it in a list
print(list(result))

print("end")

person = {
    "name": "talha",
    "age": "18"
}

result = map(lambda x: x.upper(), person.values())

# what it does it lambda takes number from the iterable object num and store it in a list
print(list(result))
print("end")

num = [1, 2, 3, 4]

result = list(filter(lambda x: x % 2 == 0, num))  # even number
print(result)
print("end")

students = [
    ('Ali', 12),
    ('Sara', 13),
    ('Ali', 8)
]
# here the lambdaa whole is the key
sorted_students = sorted(
    students, key=lambda student: student[0], reverse=True)
print(sorted_students)
print("end")

names = ["Ali", "Wasiq", "Talha", "Muhammad"]

result = sorted(names, key=len)

print(result)
print("end")

marks = {
    "Ali": 80,
    "Talha": 95,
    "Zain": 70
}

result = sorted(marks.values())

print(result)
print("end")


marks = {
    "Ali": 80,
    "Talha": 95,
    "Zain": 70
}

result = sorted(marks.items())

print(result)

print("end.")
# sorthing in a class


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age


students = [
    Student("Ali", 20),
    Student("Talha", 18),
    Student("Zain", 22)
]

result = sorted(students, key=lambda student: student.age)

for student in result:
    print(student.name, student.age)

print("end")

numbers = [1, 3, 4, 5]

total = reduce(lambda acc, x: acc+x, numbers)
print(total)

print("end")
largest = reduce(lambda lar, x: lar if lar > x else x, numbers)
print(largest)

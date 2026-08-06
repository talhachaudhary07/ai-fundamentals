# list is iterable but not an iterator(has __next__ in their dir) iterators maintains there state, this same logic is used behind for loop

from itertools import repeat
from itertools import cycle
from itertools import count

numbers = [1, 2, 3, 4, 5]

print(dir(numbers))  # no next in the dir which loops to the next

# print(next(numbers)) #raises error that not iterable if used without itter

# but we can make it iterable using iter or .__iter__

print("end")
numbers = iter([1, 2, 3, 4, 5])
# or
# numbers = [1, 2, 3, 4, 5].__iter__()


print(dir(numbers))  # has __next__ in it
for num in numbers:
    print(num)

print("end")
# same concept of stop iteration is used in here if already used cant be displayed
# print(next(numbers))


# logic behind iter for

while True:
    try:
        item = next(numbers)
        print(item)
    except StopIteration:
        break


# class iterator

class range_func_1():

    # def __init__(self, start, end) -> None:
    #     self.val = start
    #     self.end = end

    # def __iter__(self):

    #     return self

    # def __next__(self):

    #     if self.val >= self.end:
    #         raise StopIteration
    #     current = self.val
    #     self.val += 1
    #     return current

    def __init__(self, start, end) -> None:
        self.val = start
        self.end = end

    def __iter__(self):

        return self

    def __next__(self):

        if self.val <= self.end:
            current = self.val
            self.val += 1
            return current
        else:
            raise StopIteration


ran1 = range_func_1(1, 10)

for num in ran1:
    print(num)

print("end1")


class range_func():

    def __init__(self, start, end) -> None:
        self.val = start
        self.end = end

    def __iter__(self):

        # we can just run one loop multiple times gets new current value with every loop
        current = self.val
        while current <= self.end:
            yield current
            current += 1

        # return self #it is not reusable as iterators remebers there states


ran = range_func(1, 10)
for num in ran:
    print(num)

print("end")
for num in ran:
    print(num)

print("end")

# giving default values

numbers = iter([1, 2])

print(next(numbers, "finished"))  # 1
print(next(numbers, "finished"))  # 2
print(next(numbers, "finished"))  # finished wont cause an stopiteration error

print("end")

# iterating through string
word = iter("Talha")

print(next(word))
print(next(word))
print(next(word))
print(next(word))
print(next(word))

print("end")

dictionary = iter({"name": "talha",
                   "age": 18})

print(next(dictionary))  # gives keys by default
print(next(dictionary))

print("end")

dictionary = {"name": "talha",
              "age": 18}

item = iter(dictionary.values())  # values can get keys as well just use .keys

for value in item:
    print(value)

print("end")
dictionary = {"name": "talha",
              "age": 18}

item = iter(dictionary.items())  # key value pair

for key, value in item:
    print(f"{key}-{value}")

print("end")


set = {1, 2, 3, 4}
sit = (set)

for num in sit:
    print(num)

print("end")

file = open('data.txt')  # files are a build in iterable

for line in file:
    print(line)

print("end")


# same one used for fastapi with close the file after using also known as context manager
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip removes blank/white-spaces

print("end")


def get_num():
    num = int(input("enter a number"))

    return num


for num in iter(get_num, 0):  # 0 is a sentinel value

    print("enter value ", num)

print("end")


def get_word():
    word = str(input("enter a word"))

    word = word.strip().lower()
    return word


for word in iter(get_word, "stop"):  # stop is a sentinel value

    print("entered word ", word)

print("end")

# count


for i in count(1):  # count provides the variable i values non-stop (infinite iterator if not stopped)
    print(i)

    if i == 20:
        break


print("end")

for i in count(10, 2):  # steps can be given
    print(i)

    if i == 20:
        break


# repeat (cycle)


colors = cycle(['red', 'blue'])

print(next(colors))  # it repeats it however many times we specify
print(next(colors))


print("end")


for i in range(7):
    print(next(colors))


print("end")


for i in repeat("hi", 3):
    print(i)

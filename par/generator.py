#generator is a type fo iterator and are easier to make so we use it sometimes as an alternate as we dont have to define the __init__ and __next__
# a normal squaring function will be

from typing import Any


def square(nums):
    result = []
    for i in nums:
        result.append(i*i)

    return result


my_nums = square([1, 2, 3, 4, 5])

print(my_nums)

print('end')
# with generator


def square_gen(nums):  # generators dosent store them in the memory to improve performace we have to manually get each item either through looping or next

    for i in nums:
        yield (i*i)


my_nums = square_gen([1, 2, 3, 4, 5])

print(my_nums)  # return the object
# print(next(my_nums))
# print(next(my_nums))
# print(next(my_nums))
# print(next(my_nums))
# print(next(my_nums))

# or
print('end')  # we can get values from generator only once like if we drink from a bottle we cant drink that exact water again same concept applies here once gone means gone
for num in my_nums:
    print(num)


# list comprehension we can loop and multiply in same list

square_num = [x*x for x in [1, 2, 3, 4, 5]]

print(square_num)
print('end')
# we can produce generator in the same way we just use round brackets

square_num = (x*x for x in [1, 2, 3, 4, 5])
print(square_num)

# we can directly convert this generator into a list as well
print("list generator", list(square_num))
print('end')


def generator():
    print('start')
    yield 1  # it stores the logic above as well

    print('middle')
    yield 3

    print('last')
    yield 4


g2 = generator()
print(next(g2))  # = start <br> 1
print(next(g2))
print(next(g2))
print('end')


def numbers_1():
    for i in range(1, 88):
        yield i


for num in numbers_1():
    print(num)
print("end")


def even_numbers_1(nums):
    for num in nums:
        if num % 2 == 0:
            yield num


for num in even_numbers_1([1, 2, 3, 4, 5, 6]):
    print(num)

print("end")

# pipe-line


def numbers(nums):
    for num in nums:
        yield num


def even_numbers(num):

    for number in num:
        if number % 2 == 0:
            yield number


def square_num_pip(number):

    for num in number:
        yield num*num


data = numbers([1, 2, 3, 4, 5])
evens = even_numbers(data)
squared = square_num_pip(evens)


for num in squared:
    print("pipe line", num)


def my_numbers(input):
    current = input

    while current <= 5:
        yield current
        current += 1              


nums = my_numbers(0)

print(next(nums))  # 1
print(next(nums))  # 2
print(next(nums))  # 3
print(next(nums))  # 3
print(next(nums))  # 3
print(next(nums))  # 3

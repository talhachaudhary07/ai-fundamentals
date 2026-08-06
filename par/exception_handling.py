import logging
from contextlib import suppress
# # standard exceptions
# try:
#     file = open("data.txt")
#     # if file.name=="data.txt":
#     #     raise Exception  #if error goes down where the exception is and invokes it
# except FileNotFoundError as e:
#     print(e)
# except Exception as e:  # put the general error catchers at the end
#     print(e, "erororor")
# else:
#     print(file.read().strip())  # else only runs if there is not exception
# finally:
#     file.close()

# try:
#     x = int(input("enter a number"))
# except ValueError as e:
#     print(e)


# try:
#     num = int(input("enter a number1: "))
#     print(10 / num)
# except Exception as e:  # this generic error will catch all sorts of error
#     print(type(e))  # givens the type of error i.e 0 division or whatever
#     print(e)            # gives the error msg

# # key error

# student = {
#     'name': 'Ali'
# }
# try:
#     print(student['age'])
# except KeyError:
#     print('key not found')

# # for index

# try:
#     numbers = [10, 20, 30]

#     index = int(input("Enter index: "))
#     print(numbers[index])

# except ValueError:
#     print("Index must be a number")

# except IndexError:
#     print("That index does not exist")


# def withdraw1(balance, amount):
#     if amount > balance:
#         # created an error according to the logic and add exception according to the logic or do httpexception
#         raise ValueError("You do not have enough balance")

#     return balance - amount


# print(withdraw1(100, 50))
# print(withdraw1(100, 200))

# print("end")


# # custom class exceptions
# class InsufficientBalanceError(Exception):
#     pass


# def withdraw(balance, amount):
#     if amount > balance:
#         raise InsufficientBalanceError("Not enough money")

#     return balance - amount


# try:
#     new_balance = withdraw(100, 200)
# except InsufficientBalanceError as e:
#     print(e)


# # exception chaining
# def get_age(value):
#     try:
#         return int(value)
#     except ValueError as e:
#         # from e here stores the original error msg from python as well but for better readability we use the custom one
#         raise ValueError("Age must be a valid number") from e


# try:
#     age = get_age("abc")
# except ValueError as e:
#     print(e)


try:
    nums = [10, 20]
    print(nums[5])
except LookupError as e:  # lookup error is a parent and has index and key errors as its child
    print("lookup error", e)


def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("logging the error")
        raise  # re raising the error after performing some task


try:
    divide(1, 0)
except ZeroDivisionError as e:
    print(e)

# supressing the error


with suppress(FileNotFoundError):
    f = open("dataa.txt")
    print(f.read())
print("continue")


# there are lvls to logging everthing below it will be considered
logging.basicConfig(level=logging.ERROR)

try:
    10 / 0 # pyright: ignore[reportUnusedExpression]
except ZeroDivisionError:
    logging.exception("Division failed")

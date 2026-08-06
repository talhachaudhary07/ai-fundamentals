
from typing import Any


def decorator(function):
    def wrapper_func(*args, **kwargs):  # to take any positional or keywords args if passed
        return function(*args, **kwargs)

    # same name as the function what it does is call the main function to display the sub function
    return wrapper_func


# is the same as display_func=decorator(display_func) so both are same
@decorator
def display_func():
    print("display")


@decorator
def get_info(name, age):
    print(f"the name is {name} and age is {age}")

# saved = decorator(display_func)

# saved()


display_func()

get_info("talha", 18)  # this wount be able to run without args and kwargs


# can be done using classes

class decorator_class():

    def __init__(self, display_func):
        self.display_func = display_func

    def __call__(self, *args: Any, **kwds: Any) -> Any:
        return self.display_func(*args, **kwds)




@decorator_class
def display_func_2():
    print("display")


@decorator_class
def get_info_2(name, age):
    print(f"the name is {name} and age is {age}")

# saved = decorator(display_func)

# saved()


display_func()

get_info("talha", 18)  # this wount be able to run without args and kwargs


login=False
def login_required(func):
    def wrapper():
        if login:
            return func()
        else :
            print("login first")

    return wrapper

@login_required
def dashboard():
    print("your welcome")

dashboard()
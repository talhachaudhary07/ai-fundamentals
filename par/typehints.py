def add(a: str, b: str) -> str:
    return a + b


 # will just raise a warning and run cuz it just hints for dev to see what it will get and return
print(add(5, 5))  # pyright: ignore[reportArgumentType]


def return_text(text: str) -> str:

    data = text.lower().strip()
    return data


print(return_text("aLib"))


def average(scores: list[float]) -> float:
    return sum(scores) / len(scores)


print(average([1, 2, 34]))

# dict


def get_learning_rate(config: dict[str, float]) -> float:
    return config["learning_rate"]


print(get_learning_rate({
    "learning_rate": 0.001,
    "dropout": 0.2,
    "weight_decay": 0.0001
}))

#callable used to apply type hint to another passing function

from typing import Callable

def apply_function(numbers: list[int], func: Callable[[int], int]) -> list[int]:
    return [func(n) for n in numbers]


result = apply_function([1, 2, 3], lambda x: x * x)
print(result)

#we can also give them aliase's

Hii=int

def sum_func(a:Hii,b:Hii)-> Hii:
    return a+b

print(sum_func(1,2))


from typing import Union
def process(data:Union[int,str]):
    print(data)

process(100)
process('Hello')

from typing import Callable
square:Callable[[int],int]=lambda x:x*x
print(square(2))

from typing import Generator
def numbers()->Generator[int,None,None]:    #int   = this generator yields int values
                                            #None  = we are not sending values into the generator
                                            #None  = generator does not return a final value
    yield 1
    yield 2
    yield 3


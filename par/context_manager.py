# A class is a context manager if it has __enter__ and __exit__
from contextlib import contextmanager
with open("data.txt", "r") as file:
    for line in file:
        print(line.strip())  # strip removes blank/white-spaces

print("end1")

manager = open('data.txt')
file = manager.__enter__()
try:
    print(file.read().strip())
finally:
    manager.__exit__(None, None, None)
print("end2")


class open_file():

    def __init__(self, filename, mode) -> None:
        self.filename = filename
        self.mode = mode

    def __enter__(self):

        self.file = open(self.filename, self.mode)
        return self.file

    def __exit__(self, exc_type, exc, tb):
        self.file.close()


with open_file("data.txt", "r") as f:
    for data in f:
        print(data.strip())

print(f.closed)
print("end3")


class Database:
    def __enter__(self):
        print('Connected')
        return 'Database Connection'

    def __exit__(self, exc_type, exc, tb):
        print('disconnected')


with Database() as db:
    print(db)

print("end4")


# using function/context manager


@contextmanager
def open_file_func(filename, mode):
    try:
        file = open(filename, mode)
        yield file
    finally:
        file.close()


with open_file_func("data.txt", "r") as f:
    for data in f:
        print(data.strip())

print(f.closed)

print("end")


class Demo:
    def __enter__(self):
        print("Enter")
        return self

    def __exit__(self, exc_type, exc, tb):
        print("Exit")
        print("Error type:", exc_type)
        print("Error:", exc)
        print("TraceBack:", tb)

        return True  #if i return true it will ignore the error and move to the next block of code 
                     #we only do this if we want to miss errors on purpose

with Demo():
    print(10 / 0)

print("end")

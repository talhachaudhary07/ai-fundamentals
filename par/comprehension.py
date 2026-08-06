# list comprehension
nums = [1, 2, 3, 4, 5]

my_list = [n for n in nums]  # the first n means return n
print(my_list)
print("end")
my_list = [n*n for n in nums]
print(my_list)
print("end")
# using map+lambda

my_list_map = map(lambda n: n*n, nums)

print(my_list_map)
print("end")

my_list = [n for n in nums if n % 2 == 0]
print(my_list)
print("end")

# using lambda + filter

my_list = filter(lambda n: n % 2 == 0, nums)
for num in my_list:
    print(num, end=" ")
print("\nend")


# nested for loops in list comprehension

my_list = [(let, num) for let in "abcd" for num in range(4)]
print(my_list)


name = ["gdgd", "rsgss", "srs"]
f_name = ["Sfrsg", "rsrfr", "fssrs"]

# what this does is pair them in a tuple acc to their indexes
print(list(zip(name, f_name)))

# if we print it alone it will just return the object

print("end")


my_dict = {}

for names, fname in zip(name, f_name):

    my_dict[names] = fname

print(my_dict)
print("end")

# dictionary comprehension

my_dict = {names: fname for names, fname in zip(name, f_name)}
print(my_dict)
print("end")

# set comprehensions

# we use curly braces here but to diff it from dict we dont use :(pairs) we can also add nested and conditionals after it
my_set = {n for n in nums}
print(type(my_set))
print(my_set)
print("end")

#generator expression

my_gen=(n*n for n in nums)  #the round braces tells it the return is a yield where as [] are for list

for gen in my_gen:
    print(gen)

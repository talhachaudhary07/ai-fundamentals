# import argparse

# parser = argparse.ArgumentParser()

# parser.add_argument("--name", default="Guest")  # gives default value
# # forces it to be int,required will not let it run without a value
# parser.add_argument("--age", type=int, required=True)
# # if i run py3 app.py without --debug it will return false if it is mentioned it is true
# parser.add_argument("--debug", action="store_true")

# arg = parser.parse_args()

# print(arg.name)
# print(arg.age)
# print(arg.debug)


import argparse

parser = argparse.ArgumentParser()

parser.add_argument("--dataset", required=True)
parser.add_argument("--epochs", type=int, default=10)
parser.add_argument("--batch-size", type=int, default=32)
parser.add_argument("--learning-rate", type=float, default=0.001)
parser.add_argument("--debug", action="store_true")

args = parser.parse_args()

print(args.dataset)
print(args.epochs)
print(args.batch_size)
print(args.learning_rate)
print(args.debug)
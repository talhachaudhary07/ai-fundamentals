from pathlib import Path

# path = Path("data.txt")

# if inside another file
path = Path("dataa") / "data.txt"
folder=Path("123")
folder.mkdir(exist_ok=True)  #makes a folder of that name

print(path.read_text().strip())
print(path)
print(path.exists())
print(path.name)  # data.txt is the file name
print(path.suffix)  # extension is the suffix

path.write_text("hehehehhe")  # writing in file not appends so it overwrites the data
print(path.read_text())

print(path.exists())
print(path.is_file())
print(path.is_dir())

print(path.resolve())  # absolute path i.e, /Users/user/par/dataa/data.txt
print(Path.cwd())  # return the directory/root we are in /Users/user/par

print(Path.home())  # returns the main folder in which directory is stored User/user


folder = Path('dataa') #checks if it is a folder or file
print(folder.is_dir())


#Path('test').rmdir() #removes the folder only if its empty other wise error
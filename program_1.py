try:
    with open("names.txt", "r") as file:
         names = file.readlines()
    names = [name.strip() for name in names if name.strip()]
    print("Number of names in the file:", len(names))
except FileNotFoundError:
    print("Error: The file 'names.txt' was not found.")

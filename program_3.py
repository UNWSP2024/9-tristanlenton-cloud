total = 0
try:
    with open("numbers.txt", "r") as file:
        for line in file:
            try:
                number = int(line.strip())
                total += number
            except ValueError:
                print(f"Warning: Skipping invalid value '{line.strip()}'")
    print("The total of all numbers in the file is:", total)
except IOError:
    print("Error: Could not read the file 'numbers.txt'.")

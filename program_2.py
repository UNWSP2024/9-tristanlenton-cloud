import random

def main():
    count = int(input("How many random numbers should the file hold (1–1000)? "))
    if count < 1 or count > 1000:
        print("Please enter a number between 1 and 1000.")
        main()
    else:
        with open("random_numbers.txt", "w") as file:
            for _ in range(count):
                number = random.randint(1, 500)
                file.write(str(number) + "\n")
        print(f"{count} random numbers have been written to random_numbers.txt")
main()
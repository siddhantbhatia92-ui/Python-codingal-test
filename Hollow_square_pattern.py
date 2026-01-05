random_int = int(input("Please enter a random integer: "))

for i in range(random_int):
    if i == 0 or i == random_int - 1:
        print("*" *random_int)
    else:
        print("*" + " " * (random_int - 2) + "*")
1
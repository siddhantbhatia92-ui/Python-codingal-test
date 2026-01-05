user_num = int(input("Please enter a random number: "))


for i in range(1, user_num + 1):
    for j in range(1, i + 1):
        print(j, end=" ")
    print()

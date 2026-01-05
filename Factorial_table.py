def fact(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

random_int = int(input("Please enter a random integer: "))

for i in range(1, random_int + 1):
    print(f"{i}! = {fact(i)}")

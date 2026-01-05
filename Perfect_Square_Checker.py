import math
rand_num = int(input("Please enter a random number: "))
if math.sqrt(rand_num) % 1 == 0:
    print(rand_num, "is a Perfect Square")
else:
    print(rand_num, "is not a Perfect Square")
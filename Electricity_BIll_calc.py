room_units = int(input("Please enter how many units your house consumes: "))
if 100 >= room_units >= 0:
    total_bill = room_units * 5
    print("Your total bill is ",total_bill," rupees.")
elif 300 >= room_units >= 101:
    total_bill = room_units * 7
    print("Your total bill is ",total_bill," rupees.")
elif room_units > 301:
    total_bill = room_units * 10
    print("Your total bill is ",total_bill," rupees.")
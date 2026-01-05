Withdrawal_amount = int(input("Please enter how much money you withdrew: "))
bank_balance = int(input("Please enter your bank balance: "))

if Withdrawal_amount % 100 == 0 and Withdrawal_amount <= bank_balance:
    print(bank_balance - Withdrawal_amount)
else:
    print("Invalid Transaction")

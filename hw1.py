def calculate_change(bill, paid):
    change = paid - bill
    return change

bill = 2.50
paid = 4.00

result = calculate_change(bill, paid)

print("Change to return: ", result)
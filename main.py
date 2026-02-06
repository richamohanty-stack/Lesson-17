def calculate_due_amount(bill_amount, amount_paid):
    return amount_paid - bill_amount

# Given values
bill = float(input("Enter the bill amount: "))
paid = float(input("Enter the amount paid by the customer: "))

due_amount = calculate_due_amount(bill, paid)
print("The shopkeeper should return $", due_amount)
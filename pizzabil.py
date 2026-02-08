print("Thank you for choosing Python Pizza Deliveries!")
size = input()  # What size pizza do you want? S, M, or L
add_pepperoni = input()  # Do you want pepperoni? Y or N
extra_cheese = input()  # Do you want extra cheese? Y or N


bill = 0
if size == "S":
    bill = int(15)
elif size == "M":
    bill = int(20)
else:
    bill = int(25)

if add_pepperoni == "Y":
    if bill == 15:
        bill += 2
    else:
        bill += 3

if extra_cheese == "Y":
    bill += 1

print(f"Your final bill is: ${bill}.")

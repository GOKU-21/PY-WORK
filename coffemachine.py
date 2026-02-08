"""
Coffee Machine Program
A simple coffee machine simulator that manages resources, processes payments, and dispenses drinks.
"""

# Coffee machine resources
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

# Money in the machine
money = 0.0

# Drink recipes - ingredients required for each drink
MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.50,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.50,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.00,
    }
}

def print_report():
    """Print the current resource values and money in the machine."""
    print(f"Water: {resources['water']}ml")
    print(f"Milk: {resources['milk']}ml")
    print(f"Coffee: {resources['coffee']}g")
    print(f"Money: ${money}")

def check_resources(drink_name):
    """
    Check if there are enough resources to make the selected drink.
    Returns True if resources are sufficient, False otherwise.
    """
    drink = MENU[drink_name]
    for item in drink["ingredients"]:
        if resources[item] < drink["ingredients"][item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True
    # for ingredient, amount_needed in drink["ingredients"].items():
    #     if resources[ingredient] < amount_needed:
    #         print(f"Sorry there is not enough {ingredient}.")
    #         return False
    # return True

def process_coins():
    """
    Prompt user to insert coins and calculate the total value.
    Returns the total monetary value of coins inserted.
    """
    print("Please insert coins.")
    quarters = int(input("How many quarters?: "))
    dimes = int(input("How many dimes?: "))
    nickles = int(input("How many nickles?: "))
    pennies = int(input("How many pennies?: "))
    
    total = quarters * 0.25 + dimes * 0.10 + nickles * 0.05 + pennies * 0.01
    return total


def check_transaction(money_inserted, drink_cost):
    """
    Check if the transaction is successful.
    Returns True if user inserted enough money, False otherwise.
    """
    if money_inserted < drink_cost:
        print("Sorry that's not enough money. Money refunded.")
        return False
    else:
        # Calculate and return change if necessary
        change = money_inserted - drink_cost
        #change = round(change, 2)  # Round to 2 decimal places
        if change > 0:
            print(f"Here is ${change:.2f} in change.") # Format change to 2 decimal places
        return True


def make_coffee(drink_name):
    """
    Deduct the required ingredients from resources and dispense the drink.
    """
    drink = MENU[drink_name]
    
    # Deduct ingredients
    for ingredient, amount in drink["ingredients"].items():
        resources[ingredient] -= amount
    
    # Dispense the drink
    print(f"Here is your {drink_name} ☕. Enjoy!")

def coffee_machine():
    """Main function to run the coffee machine."""

    global money

    is_on = True
        
    while is_on:
            # Prompt user for their choice
            choice = input("What would you like? (espresso/latte/cappuccino): ").lower()
            
            if choice == "off":
                # Turn off the machine
                is_on = False
                print("\n "* 20)  # Clear the console
                print("Coffee machine is turning off. Goodbye!")
            
            elif choice == "report":
                # Print the current report
                print_report()

            elif choice in MENU:
                # Process drink order
                drink = MENU[choice]
                print(f"You have selected {choice}. It costs ${drink['cost']:.2f}.")
                
                # Check if resources are sufficient
                if check_resources(choice):
                #Process coins
                    payment = process_coins() 
                     # Check if transaction is successful
                if check_transaction(payment, drink["cost"]):
                    # Add drink cost to machine's money
                    money += drink["cost"]
                    
                    # Make the coffee
                    print("\n" * 3)
                    print(f"Processing your {choice}...")
                    make_coffee(choice)
        
            else:
                print("Invalid selection. Please choose espresso, latte, or cappuccino.")

# Run the coffee machine
if __name__ == "__main__":
    coffee_machine()
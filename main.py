coffeeMachine = True
money = 0

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}

resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def sufficient(coffe):
    """if sufficient resources then say enter coin"""
    for i in MENU[coffe]["ingredients"]:
        if MENU[coffe]["ingredients"][i] > resources[i]:
            print(f"There is not enough {i}")
            return False
    else:
        return True




def report(monee):
    """print report the current resource values."""
    print(f"Water: {resources['water']}")
    print(f"Milk: {resources['milk']}")
    print(f"Coffee: {resources['coffee']}")
    print(f"Money: {monee}")

def choice_user():
    """what u would like espresso/latte/cappuccino ask after every action completed"""

    while True:
        c = input("What would you like? (espresso/latte/cappuccino): ").lower()
        if c in ["espresso","latte","cappuccino","off","report"]:
            return c
        print("Enter valid value.")


def coins(coffe):
    """take coin input return its total"""
    print(f"please insert ${MENU[coffe]["cost"]} ")
    quarters = float(input("How many quarters: ")) * 0.25
    dimes = float(input("How many dimes: "))  * 0.10
    nickles = float(input("How many nickles: ")) * 0.05
    pennies = float(input("How many pennies: ")) * 0.01
    return quarters + dimes + nickles + pennies

def payment_success(coffee,total):
    """#check transaction successfully if not refund and apologize if more the give change return profit"""
    price = MENU[coffee]["cost"]
    if total == price:

        return total
    elif total < price:
        print("Sorry that's not enough money. Money refunded.")
        return 0
    elif total > price:
        change = round(total - price,2)
        print(f"Here is your ${change} change.")

        return price
    else:
        return 0

while coffeeMachine:
    choice = choice_user()
    if choice in ["espresso","latte","cappuccino"]:
        # cheek if resources sufficient is not should not make the coffee
        if sufficient(choice):
            profit = payment_success(choice,coins(choice))
            if profit:
                for x in MENU[choice]["ingredients"]:
                    resources[x] -= MENU[choice]["ingredients"][x]
                money += profit
                print(f"Here is your {choice} ☕")
    # off functionality when entered everything end
    elif choice == "off":
        coffeeMachine = False
    elif choice == "report":
        report(money)


















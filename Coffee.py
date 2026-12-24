

MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5 ,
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
        "cost": 2,
    }
}

resource = {"water":300,"milk":200,"coffee":100}

def is_resource_sufficient(order_ingredients):
    """Returns True if order can be made and False if ingredients is not sufficient """
    for item in order_ingredients:
        if order_ingredients[item]>resource[item]:
            print(f"Sorry there is not enough {item}.")
            return False
    return True

def process_coins():
    """returns the total value of coins inserted"""
    print("Please insert Coins ! ")
    total =int (input ("How many quarters ($0.25)? "))*0.25
    total +=int (input ("How many dimes ($0.1)? "))*0.1
    total +=int (input ("How many nickles ($0.05)? "))*0.05
    total +=int (input ("How many pennies ($0.01)? "))*0.01
    return total

def is_transaction_successful(money_recieved,drink_cost):
    """Returns true when payment is accepted or False if payment was less"""
    if money_recieved>=drink_cost:
        change = round(money_recieved-drink_cost,2)
        print(f"Here is ${change} in change . ")
        global profit
        profit+=drink_cost
        return True
    else :
        print("Sorry thats not enough money . Money refunded .")
        return False

def make_coffee(drink_name , order_ingredients):
    """Deduct the required ingedients from the resources."""
    for item in order_ingredients:
        resource[item] -=order_ingredients[item]
    print(f"Here is your {drink_name} ❤️")
     
profit=0

is_on=True
while is_on:
    choice=input("What will you like? (expresso,latte,cappuccino) : ")
    if choice == "off":
        is_on=False
    elif choice =="report":
        print(f"Water :  {resource['water']} mL")
        print(f"Milk : {resource['milk']} mL")
        print(f"Coffee : {resource['coffee']} mL")
        print(f"Money : ₹{profit}")

    else:
        drink=MENU[choice]
        if is_resource_sufficient(drink["ingredients"]):
            payment = process_coins()
            if is_transaction_successful(payment,drink["cost"]):
                make_coffee(choice , drink["ingredients"])
            



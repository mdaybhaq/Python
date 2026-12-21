store = "MyShop"  # Global variable

def calc_total(*prices, **options):
    print("Store:", store)  # Access global variable

    discount = options.get("discount", 10)  # Default 10%
    tax = options.get("tax", 5)  # Default 5%

    subtotal = sum(prices)  # Add item prices

    after_discount = subtotal * (1 - discount / 100)
    total = after_discount * (1 + tax / 100)

    note = "Calculated inside function"  # Local variable
    print(note)

    return total

# Call function and print result
print(calc_total(100, 200, 50, discount=8))
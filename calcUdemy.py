import art1
def add(n1,n2):
    return n1+n2
def subtract(n1,n2):
    return n1-n2
def multiply(n1,n2):
    return n1*n2
def divide(n1,n2):
    return n1/n2

operations = {"+":add,"-":subtract,"*":multiply,"/":divide}

def calculator():
    print(art1.art1)
    should_accumulate = True
    num1 = float(input("Enter 1st number : "))
    while should_accumulate:
        
        for symbol in operations.keys():
            print(symbol)

        operation_symbol = input("Pick any operation : ")

        num2=float(input("Enter 2nd number : "))

        answer=(operations[operation_symbol](num1,num2))
        print(answer)

        choice = input(f'Type "y" to continue with {answer}, or type "n" to start a new calculation: ')
        if choice == "y":
            num1=answer
        else:
            should_accumulate=False
            print("\n" * 20)
            calculator()

calculator()
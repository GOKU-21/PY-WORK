# def operations(num1, op):
#     n2=float(input('Whats the next number? : '))

#     result=""
#     if op== "+":
#         P=num1+n2
#         print(f"{num1} + {n2} = {P} ")
#         result=P

#     elif op=="-":
#         M=num1-n2
#         print(f"{num1} - {n2} = {M} ")
#         result=M

#     elif op=="*":
#         Mu=num1*n2
#         print(f"{num1} * {n2} = {Mu} ")
#         result=Mu

#     elif op=="/":
#         D=num1/n2
#         print(f"{num1} / {n2} = {D} ")
#         result=D

#     return result


# sc=True
# n1=float(input('Whats the first number? : '))
# while sc==True:

       

#         print("""            + \n
#             -  \n
#             *  \n
#             /  \n""")

#         Op=input("Pick an operation : ")
#         result=operations(num1=n1, op=Op)
     

#         further=input(f"Type 'y' to continue calculating with {result}, or type 'n' to start with a new calculation:  ") 
#         if further == "y":
#            n1=result
        
#         else:
#             sc=False

import ascii_art

def add(n1, n2):
    return n1 + n2


def subtract(n1, n2):
    return n1 - n2


def multiply(n1, n2):
    return n1 * n2


def divide(n1, n2):
    return n1 / n2


operations = {
    "+": add,
    "-": subtract,
    "*": multiply,
    "/": divide
}

# print(operations["+"](4,1))

# print(operations["*"](4,8))
def calculator():
    print(ascii_art.logo)
    sc=True
    n1 = float(input('Whats the first number? : '))
    while sc:
    

        for symbols in operations:
            print(symbols)

        Op = input("Pick an operation : ")
        n2 = float(input('Whats the next number? : '))
        answer = operations[Op](n1=n1, n2=n2)
        print(f"{n1} {Op} {n2} = {answer}")

        further = input(
            f"Type 'y' to continue calculating with {answer}, or type 'n' to start with a new calculation:  ")

        if further == "y":
            n1=answer

        else:
            sc=False
            print("\n" * 20)
            calculator()

calculator()
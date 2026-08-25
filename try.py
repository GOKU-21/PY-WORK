# rows=int(input("enter num of rows: "))
# k=0

# for i in range(1, rows+1):
#     for space in range(1, (rows-i)+1):
#         print(end="  ")

#     while k!=(2*i-1):
#         print("* ", end="")
#         k+=1
#     k=0
#     print()
     


# def life_in_weeks(x):
#     x = x*52
#     result = 4680 - x 
#     print(f"You have {result} weeks left.")
    

# age = int(input("Enter age: "))
# life_in_weeks(age)

#---------------------------------------------------------------------------------------------------------------------------------

# def greet_with(name, location):
#     print(f"Hello {name}")
#     print(f"hows it in {location}")


# greet_with(location="UP",name="gokul")    

# -------------------------------------------------------------------------------------------------------------------------------

# def encrypt(org_text, shift):
#     cipher_text=""

#     for letter in org_text:
    
#         shifted_position = alphabet.index(letter) + shift

#         shifted_position %= len(alphabet) 
#         cipher_text += alphabet[shifted_position]
 
#     print(f"Here is the encoded result: {cipher_text}")


# def decode(org_text, shift):
#     decipher_text=""

#     for letter in org_text:
#         shifted_position = alphabet.index(letter) - shift

#         shifted_position %= len(alphabet) 
#         cipher_text += alphabet[shifted_position]

#     print(f"Here is the decoded result: {decipher_text}")

    
# def caesar(org_text, shift, encode_or_decode):
#     output_text=""
#     if encode_or_decode== 'decode':
#             shift *= -1
    
#     for letter in org_text:

        
    
#         shifted_position = alphabet.index(letter) + shift

#         shifted_position %= len(alphabet) 
#         output_text += alphabet[shifted_position]
 
#     print(f"Here is the {encode_or_decode}d result: {output_text}")


    
# alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
# b=input("Type 'encode' to encrypt, type 'decode' to decrypt: \n").lower()
# text=input("Type your msg:\n").lower()
# shift=int(input("Type the shift number:\n"))

# caesar(org_text=text, shift=shift, encode_or_decode=b)

# ---------------------------------------------------------------------------------------------------------------------------------

#dictionaries:

# prog_dict= {
#     "bug" : "shbfiueiuh",
#     "mob" : "fiugiuruho",
#     "lok" : "idbfiueu",
# }

# print(prog_dict)

#to edit or add:

# prog_dict["eiubf"] = "enfun"

#to wipe out:
# prog_dict={}

#to loop through :
# for key in prog_dict:
#     print(f"{key}")
#     print(f"{prog_dict[key]}\n")
 
#NESTING


# t={"france":["gg","ll"]}
# print(t["france"][0]) 

# list=["a","b",["c","d"]]
# print(list[2][1])

# #nested dicts
# d={"lo":"fijngunu","kj":{"va":"laro"}}
# print(d)

#nested everything:
# t={"france":{
#     "cities_visi":["gg","ll"],
#     "amount": 12
# },
# "ger":{
#     "cities_visi":["hh","tt", "kg"],
#     "amount": 4
# }}

# #to retrieve :
# print(t["ger"]["cities_visi"][2])




# def auction(name, bid):
#     bidders={name:bid}
#     sc=input("any other bidder?").lower()
#     if sc == "no":
#             shud_continue=False
#     print("\n "* 20)

#     shud_continue=True
#     while shud_continue:
#         n=input("wts ur name?: ")
#         a=int(input("wts ur bid?: $"))
#         bidders[n]=a
#         sc=input("any other bidder?").lower()
#         print("\n "* 20)
#         if sc == "no":
#             shud_continue=False
    
    
#     final=0   
#     for value in bidders:

#         # print(bidders[value])
#         if bidders[value]> final: 
#             final=bidders[value]
#             winner = value
#                                                               # print(max(bidders, key=bidders.get))
#     print(f"The winner is {winner} with a bid of ${final}")








# naam=input("wts ur name?: ")
# amount=int(input("wts ur bid?: $"))
# # print("\n "* 20)
# auction(naam, amount)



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
# while sc==True:
#     n1=float(input('Whats the first number? : '))
#     print("""          + \n
#           -  \n
#           *  \n 
#           /  \n""")
    
#     Op=input("Pick an operation : ")
    
#     result=operations(num1=n1, op=Op)
#     further=input(f"Type 'y' to continue calculating with {result}, or type 'n' to start with a new calculation:  ").lower
#     if further == "n":
#         sc=False



# def format_name(n1,n2):
#     """takes ur first and last name 
#     and format it to return the title
#     case version.b """

#     if n1=="" or n2=="":
#         return "You did not provide valid inputs"
    
#     f1= n1.title()
#     f2= n2.title()
    
#     return f"Result: {f1} {f2}"


# print(format_name(input("wts ur first name?"),input("wts yr second name ?")))

# def f_1(text):
#     return text + text 

# def f_2(text):
#     return text.title()

# op=f_2(f_1("hello"))
# print(op)


#assigning func to variable:
# def add(n1, n2):
#     return n1 + n2

# my_operation= add
# print(my_operation(2,3))
# import random

# cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]

# c={
#     "C1": random.choice(cards)
#     # "C2": random.choice(cards)
# }
# print(f"    Computer's first card: {c['C1']}")
# while c["C1"]<16:
#     c["C2"]=random.choice(cards)


# def is_prime(n):
#     if n < 2:
#         return False
#     for i in range(2, n):
#         if n % i == 0:
#             return False
#     return True

# print(is_prime(5))



# try:    #used to handle errors such as value error
#     age = int(input("Enter your age: "))
# except ValueError:
#     print("Invalid input. Please enter a numeric value for age. eg '25'")
#     age = int(input("Enter your age: "))

# if age >= 18:
#     print(f"You are eligible to vote at age {age}")

# import random
# import maths

# def mutate(a_list):
#     b_list = []
#     new_item = 0
#     for item in a_list:
#         new_item = item * 2
#         new_item += random.randint(1, 3)
#         new_item = maths.add(new_item, item)
#         b_list.append(new_item)
#     print(b_list)

# mutate([1,2,3,4,5])    

# king= "gulli"
# # print(f"{king} and 'dhjbfu' ")
# ____________________________________________________________________________________________________________


# class Student:
#     name = "gokul"

# s1=Student()
# print(s1.name)    
# s2=Student()
# print(s1.name)    
def transform_text(value):
	result = []

	for character in value:
		if character.isdigit():
			result.append("*")
		elif character.isalnum():
			result.append(character)
		else:
			result.append("1")

	return "".join(result)


entry = input("Enter a string: ")
print(transform_text(entry))

_____________________________________________________________________________________

# def transform_text(value):
#     result = []

#     for character in value:
#         if "0" <= character <= "9":
#             result.append("*")
#         elif ("a" <= character <= "z") or ("A" <= character <= "Z"):
#             result.append(character)
#         else:
#             result.append("1")

#     return "".join(result)


# entry = input("Enter a string: ")
# print(transform_text(entry))

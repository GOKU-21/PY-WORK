import random
# toss=input("Heads or Tails??")
# upp=(toss[0]).upper() + (toss[1]+toss[2]+toss[3]+toss[4]) 
# print(upp)
# ran_num=random.randint(0, 1)
# if ran_num==0:
#     print("Heads")
# else:
#     print("Tails")    



names = (input("Names? (caps only)")).split()
# print(names)
 
# names = names_string.split(", ")
# The code above converts the input into an array seperating
#each name in the input by a comma and space.
num_items= len(names)
random_choice=random.randint(0, num_items-1)
to_pay=names[random_choice]

print(f"{to_pay} is going to buy the meal today!")
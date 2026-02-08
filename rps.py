rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
import random

game_img = [rock, paper, scissors]
user_turn = int(input("What do you choose? Type 0 for rock, 1 for paper and 2 for scissors!\n"))
print("You chose:\n")
if user_turn >=3 or user_turn < 0:
  print(" ")

else:
  print(game_img[user_turn])



# if user_turn == 0: 
#   print(rock)
# elif user_turn == 1:
#   print(paper)
# elif user_turn == 2:
#   print(scissors)


print("Computer chose:\n")
cc = random.randint(0, 2)
print(game_img[cc])


if user_turn == cc:
  print ("draw!")
elif user_turn == 0 and cc == 1:
  print("You lose.")
elif user_turn == 1 and cc == 0:
  print("You won!")
elif user_turn == 2 and cc == 0:
  print("You lose.")
elif user_turn == 0  and cc == 2:
  print("You won!")
elif user_turn == 1 and cc == 2:
  print("You lose!")    
elif user_turn == 2 and cc == 1:
  print("You won!")
elif user_turn >=3 or user_turn < 0:
  print("You chose an invalid number! you lose")
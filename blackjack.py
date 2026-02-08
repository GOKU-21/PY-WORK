import random
from ascii_art import logo

def deal_card():
    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    card = random.choice(cards)
    return card

def calc(cards):
    if sum(cards)==21 and len(cards)==2:
        return 0
    
    if 11 in cards and sum(cards)>21:
        cards.remove(11)
        cards.append(1)
        
    return sum(cards)

def compare(user_score, comp_score):
    if user_score==comp_score:
        return "Draw 🙃 "
    elif comp_score==0:
        return "Lose, opponent has Blackjack 😱 "
    elif user_score==0:
        return "Win with a Blackjack 😎 "
    elif user_score >21:
        return "You went over. You lose 😭 "
    elif comp_score>21:
        return "Opponent went over. You win 😁 "
    elif user_score > comp_score:
        return "You win 😁"
    else:
        return "You lose 😤"

def play_game():
    print(logo)
    user_cards=[]
    comp_cards=[]
    comp_score=-1
    user_score=-1
    is_game_over=False

    for _ in range(2):
        user_cards.append(deal_card())
        comp_cards.append(deal_card())

    while not is_game_over:
        user_score=calc(user_cards)
        comp_score=calc(comp_cards)
        print(f"    Your cards : {user_cards}, current score: {user_score}")
        print(f"    computer's first card: {comp_cards[0]}")


        if user_score==0 or comp_score==0 or user_score>21:
            is_game_over=True
        else:
            user_shud_deal=input("Type 'y' to get another card, type 'n' to pass: ")
            if user_shud_deal=='y':
                user_cards.append(deal_card())
            else:
                    is_game_over=True
            

    while comp_score!=0 and comp_score < 17:
        comp_cards.append(deal_card())
        comp_score=calc(comp_cards)
    print(f"Your final hand: {user_cards}, final score: {user_score}")
    print(f"Computer's final hand: {comp_cards}, final score: {comp_score}")
    print(compare(user_score=user_score, comp_score=comp_score))

while input("Do you want to play a game of Blackjack? Type 'y' or 'n': ") == 'y':
    print("\n" *20)
    play_game()







# def another_card(csy,csc):
#     sc=input("Type 'y' to get another card, type 'n' to pass: ")
#     if sc=='y':
#         y["U3"]=random.choice(cards)
#         csy=csy+y["U3"]
#         print(f"    Your cards : [{y['U1']},{y['U2']},{y['U3']}], current score: {csy}")
#         if csy ==21:
#             if ( y["U1"] or y["U2"] )== 11:
#                 print("BlackJack!! You WIN!")
#         elif csc ==21:
#             print("lose!") 
#         elif csy>21:
#             if (y["U1"] or y["U2"] )== 11:     #checking for an ace
#                 if y["U1"] ==11:
#                     y["U1"]=1
#                     print(csy)
#                     if csy > 21:
#                      print("lose")
#                     else:
#                         another_card(csy=csy,csc=csc)
#                 elif y["U2"] ==11: 
#                     y["U2"]=1
#                     print(csy)
#                     if csy > 21:
#                      print("lose")
#                     else:
#                          another_card(csy=csy,csc=csc)   

#             else:
#              print("lose")        
#         else:
#          another_card(csy=csy,csc=csc)
    
    

# # def another_card_comp(csc):
# #     while csc<16:
# #         # for num in range (1,5):
# #         #     c[num]





# import random
# cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]


# st = input("Do you wamt to play a game of BlackJack? Type 'y' or 'n' :")

# # yours=[]
# y = {
#     "U1": random.choice(cards),
#     "U2": random.choice(cards)
# }

# csy = y["U1"]+y["U2"]
# print(f"    Your cards : [{y['U1']},{y['U2']}], current score: {csy}")

# c={
#     "C1": random.choice(cards),
#     "C2": random.choice(cards)
# }
# csc=c["C1"]+c["C2"]
 
# print(f"    Computer's first card: {c['C1']}")
# print(f"     #{csc}")

 

# if csy ==21:
#     if ( y["U1"] or y["U2"] )== 11:
#         print("BlackJack!! You WIN!")
# elif csc ==21:
#     print("lose!") 
# elif csy>21:
#     if (y["U1"] or y["U2"] )== 11:     #checking for an ace
#         if y["U1"] ==11:
#             y["U1"]=1
#             print(csy)
#             if csy > 21:
#                 print("lose")
#             else:
#                 another_card(csy=csy,csc=csc)
#         elif y["U2"] ==11: 
#             y["U2"]=1
#             print(csy)
#             if csy > 21:
#                 print("lose")
#             else:
#                 another_card(csy=csy,csc=csc)   

#     else:
#         print("lose")        
# else:
#     another_card(csy=csy,csc=csc)


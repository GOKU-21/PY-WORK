import random
from hangman_words import word_list
from hangman_art import HANGMANPICS, logo

print(logo)
 
chosen_word = random.choice(word_list)
# print(chosen_word)

placeholder = ""
for i in range(len(chosen_word)):
    # print("_", end=" ")
    placeholder += "_"
print(placeholder)
print("\n")

lives=6
 

correct_letters = []
game_over = False
while not game_over:
    print(f"********************* {lives}/6 LIVES LEFT *********************")
    display = ""
    letter_guessed = input("Guess a letter: \n").lower()
    if letter_guessed in correct_letters:
        print (f"You've already guessed: {letter_guessed}")
    for x in chosen_word:
        if x == letter_guessed:
            display += x
            correct_letters.append(x)
            # print(x, end=" ")
        elif x in correct_letters:
            display += x
        else:
            display += "_"
            # print("_", end=" ")

    print(display)
    

    if letter_guessed not in chosen_word:
        lives-=1
        print(f"You guessed {letter_guessed}, that's not in the word. You lose a LIFE!")
        if lives==0:
            game_over=True
            print(f"********************* IT WAS '{chosen_word}'.  YOU LOSE :( *********************")

    if "_" not in display:
        game_over = True
        print("********************* YOU WIN!! *********************")
    
     
    print(HANGMANPICS[lives])
        
         
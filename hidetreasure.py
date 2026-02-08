line1 = ["⬜️", "️⬜️", "️⬜️"]
line2 = ["⬜️", "⬜️", "️⬜️"]
line3 = ["⬜️️", "⬜️️", "⬜️️"]
map = [line1, line2, line3]
print("Hiding your treasure! X marks the spot.")
position = input() # Where do you want to put the treasure?
letter = position[0].upper()  
ABC = ["A", "B", "C"]
letter_index = ABC.index(letter)
num_index = int(position[1]) - 1
map[num_index][letter_index] = "X"
print(f"{line1}\n{line2}\n{line3}")

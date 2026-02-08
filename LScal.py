def LScal(name1,name2):
    print("The Love Calculator is calculating your score...")
    # name1 = input() # What is your name?
    # name2 = input() # What is their name?
    combined_names=name1+name2
    lower_cased=combined_names.lower()
    t=lower_cased.count("t")
    r=lower_cased.count("r")
    u=lower_cased.count("u")
    e=lower_cased.count("e")

    first_num=t+r+u+e

    l=lower_cased.count("l")
    o=lower_cased.count("o")
    v=lower_cased.count("v")
    e=lower_cased.count("e")

    second_num=l+o+v+e

    ls= int(str(first_num) + str(second_num))

    if ls<10 or ls>90:
        print(f"Your love score is {ls}, you go together like coke and mentos.")
    elif (ls>=40) and (ls<=50):
        print(f"Your love score is {ls}, you are  alright together.")
    else:
        print(f"Your love score is {ls}.")    

name1 = input() # What is your name?
name2 = input() # What is their name?

LScal(name1,name2)



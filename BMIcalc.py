print("heyy")

height = float(input()) #in meters 
weight = int(input())   #in kgs
BMI=weight/(height**2)
BMI=round(BMI, 2) 
if BMI >=35:
    print(f"Your BMI is {BMI},"+" you are clinically obese.")
elif BMI>=30:
             print(f"Your BMI is {BMI},"+" you are obese.")
elif BMI >= 25:
             print(f"Your BMI is {BMI},"+" you are slightly overweight.")       
elif BMI > 18.5:
              print(f"Your BMI is {BMI}, "+" you are normal weight.")   
else:
 print(f"Your BMI is {BMI} ," + " You are underweight.")                  

            
# height = float(input())
# weight = int(input())
# BMI=weight/(height**2)
# BMI=round(BMI, 2) 
# if BMI >=35:
#     print(f"Your BMI is {BMI},"+" you are clinically obese.")
# elif BMI>=30:
#              print(f"Your BMI is {BMI},"+" you are obese.")
# elif BMI >= 25:
#              print(f"Your BMI is {BMI},"+" you are slightly overweight.")       
# elif BMI > 18.5:
#               print(f"Your BMI is {BMI}, "+" you are normal weight.")   
# else:
#  print(f"Your BMI is {BMI} ," + " You are underweight.")                  

            

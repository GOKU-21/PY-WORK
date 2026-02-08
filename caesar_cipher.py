def caesar(org_text, shift, encode_or_decode):
    output_text=""
    if encode_or_decode== 'decode':
            shift *= -1
    
    for letter in org_text:

        if letter not in alphabet:
             output_text += letter
        else:
            shifted_position = alphabet.index(letter) + shift

            shifted_position %= len(alphabet) 
            output_text += alphabet[shifted_position]
    
    print(f"Here is the {encode_or_decode}d result: {output_text}")
    
    

import ascii_art
print(ascii_art.logo)
    
alphabet=['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']

should_continue=True

while should_continue:
    b=input("Type 'encode' to encrypt, type 'decode' to decrypt: \n").lower()
    text=input("Type your msg:\n").lower()
    shift=int(input("Type the shift number:\n"))
    caesar(org_text=text, shift=shift, encode_or_decode=b)
    
    restart=input("Type 'yes' if you want to go again. Otherwise type 'no':\n").lower()
    if restart == 'no':
        should_continue=False
        print("Goodbye") 
    
    
         



 
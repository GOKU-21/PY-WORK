import ascii_art
print(ascii_art.logo)


def highest_bidder(bidders):
    final=0   
    for value in bidders:

        # print(bidders[value])
        if bidders[value]> final: 
            final=bidders[value]
            winner = value
                                                              # print(max(bidders, key=bidders.get))
    print(f"The winner is {winner} with a bid of ${final}.")


bidders={}
shud_continue=True
while shud_continue:
        n=input("Whats your name?: ")
        a=int(input("Whats your bid?: $"))
        bidders[n]=a
        sc=input("Any other bidder? Type 'yes' or 'no' : ").lower()
        print("\n "* 20)
        if sc == "no":
            shud_continue=False
        
highest_bidder(bidders)      
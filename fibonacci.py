nterms = int(input("how many terms? "))
n1, n2 = 0, 1

if nterms <= 0:
    print("pls enter +ve integer ")
elif nterms == 1:
    print("fibonacci seq upto",nterms,":")
    print(n1)
elif nterms == 2:
    print("fibonacci seq upto",nterms,":")
    print(n1)
    print(n2)
else:
    print("fibonacci seq: ")
    print(n1)
    print(n2)
    for i in range(3,nterms+1):
        nth = n1 + n2
        print(nth)
        n1=n2
        n2=nth
        


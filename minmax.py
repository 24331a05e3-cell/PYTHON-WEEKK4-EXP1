#24331A05E3
#min & max of 3
A = int(input("enter A value:"))
B = int(input("enter B value:"))
C = int(input("enter C value:"))
#maximum
if A>B and A>C:
    print("maximum number is:",A)
elif B>A and B>C:
    print("maximum number is:",B)
else:
    print("maximum number is:",C)
#minimum
if A<B and A<C:
    print("minimum number is:",A)
elif B<A and B<C:
    print("minimum number is:",B)
else:
    print("minimum number is:",C)

ticket=int(input())
price=float(input())
c=int(input())
amount=ticket*price
if ticket>=15 and c==1:
    d=25
    print("max discount + student")
elif ticket>=15 and c==0:
    d=20
    print("max discount")
elif ticket>=15 and c==1:
    d=5
    print("student")
else:
    d=0
    print("no discount")
print(amount-(amount*d/100))
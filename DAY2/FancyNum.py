num=int(input())
flag=0
while num!=0:
    d1=num%10
    num=num//10
    d2=num%10
    if d1>d2:
        flag=1
    elif d1<d2:
        flag=2
    else:
        flag=0
if flag==2:
    print("Increasing Fancy Number")
elif flag==1:
    print("Decreasing Fancy Number")
else:
    print("Not a Fancy Number")
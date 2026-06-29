num= list(map(int, input().split()))
odd=0
even=0
for n in num:
    if n%2==0:
        even+=1
    else:
        odd+=1
print("Odd: ",odd)
print("Even: ",even)
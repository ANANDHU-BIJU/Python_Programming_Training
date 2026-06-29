def mcCarthy(n):
    if n>100:
        return n-10
    return mcCarthy(mcCarthy(n+11))

#Divider code
n=int(input("Enter the Number : "))
print("Number: ",mcCarthy(n))
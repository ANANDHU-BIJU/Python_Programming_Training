n=float(input())
if n>=0 and n<1:
    print("No Rain")
elif n>=1 and n<5:
    print("Light Rain")
elif n>=5 and n<10:
    print("Moderate Rain")
else:
    print("Heavy Rain")
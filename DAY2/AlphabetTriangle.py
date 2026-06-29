n=int(input())
for i in range(n):
    m=65
    for j in range(i+1):
        print(chr(m),end=" ")
        m=m+1
    print()
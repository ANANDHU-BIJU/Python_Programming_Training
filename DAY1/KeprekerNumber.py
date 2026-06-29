N=int(input())
sqr=N*N
digits=len(str(N))
right=sqr%(10**digits)
left=sqr//(10**digits)
if right+left==N:
    print("Kepreker Number")
else:
    print("Not Kepreker Number")
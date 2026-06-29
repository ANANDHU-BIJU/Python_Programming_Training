name=str(input())
mid=(len(name)//2)
firstpart=name[:mid]
secondpart=name[mid:]
rev1=firstpart[::-1]
rev2=secondpart[::-1]
print(rev1+rev2)
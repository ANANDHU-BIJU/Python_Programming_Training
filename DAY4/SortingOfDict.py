P=eval(input())
choice=input("KeY/PRICE : ")
def get_value(item):
    return item[1]
if choice=="KEY":
    sorted_dict=dict(sorted(P.items()))
    print("Sorted Dict: ",sorted_dict)
elif choice=="PRICE":
    sorted_dict=dict(sorted(P.items(),key=get_value))
    print("Sorted Dict: ",sorted_dict)
else:
    print("Invalid Choice")

#{'Laptop': 800, 'Mobile': 400, 'TV': 600, 'Headphones': 100}
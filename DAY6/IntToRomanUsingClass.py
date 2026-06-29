class Conversion:
    def int_to_roman(self,num):
        romanvalue=["M","CM","D","CD","C","XC","L","XL","X","IX","V","IV","I"]
        integer=[1000,900,500,400,100,90,50,40,10,9,5,4,1]
        romanequals=""
        
        for i in range(len(integer)):
            while num>=integer[i]:
                romanequals+=romanvalue[i]
                num-=integer[i]

        return romanequals
num=int(input("Enter the number : "))
obj=Conversion()
print(obj.int_to_roman(num))
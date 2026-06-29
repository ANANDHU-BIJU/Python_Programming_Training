# Fun with same name inside a class
class Demo:
    #def add(self,a):
    #    print(a)

    #def add(self,a,b):
    #   print(a+b)
    def add(self,*numbers):
        print(sum(numbers))

#Main
obj=Demo()
obj.add(10)
obj.add(10,20)
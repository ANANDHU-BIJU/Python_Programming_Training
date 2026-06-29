class Dog:
    def sound():
        print("Bow Bow")
    def eat(self):
        print("Dog is eating")
class Cat(Dog):
    def sound():
        print("MEOW MEOW")
    
d=Cat()
d.eat()



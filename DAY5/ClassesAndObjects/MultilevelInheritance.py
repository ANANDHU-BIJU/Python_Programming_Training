class Grandfather:
    def Skill(self):
        print("Reading Current Affairs")

class Father(Grandfather):
    def FatherSkill(self):
        print("Makes Money")

class Son(Father):
    def SonSkill(self):
        print("1.Watching reels\n2.Sleeping\n3.Studying")

#Instances of son
son=Son()
son.Skill()
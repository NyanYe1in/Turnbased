import pyfiglet

class Player:

    def __init__(self,name):
        self.hp =700
        self.max_hp = 1000
        self.damage = 100 
        self.name = name
        self.mp = 50
        self.max_mp = 150

    def attack(self,target):
        target.hp -= self.damage
        print(f"{self.name} attack {target.name}")
        print(f"💥{self.damage}")
        print("_"*10)
      

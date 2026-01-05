import random 
import pyfiglet
class Enemy:
    def __init__(self,name,hp,damage,):
        
        self.name = name
        self.hp = hp
        self.damage = damage

    def attack(self,target):

        target.hp -= self.damage
        print(f"{self.name} attacks {target.name}")
        print(f"💥{self.damage} damage")
        #print(f"Enemy HP {self.hp}")
        #print(f"{target.name} Hp {target.hp}")
        print("_"*10)

    def take_action(self,target):
        self.attack(target)

class Slime(Enemy):

    def __init__(self):
        super().__init__(name = "Slime💩", 
                         hp= 90, 
                         damage = 50)

class Goblin(Enemy):

    def __init__(self):
        super().__init__(name = "Goblin🤢", 
                         hp= 1000, 
                         damage = 10)

class Orc(Enemy):

    def __init__(self):
        super().__init__(name = "Orc🧌", 
                         hp= 1100, 
                         damage = 110)

class Demon(Enemy):

    def __init__(self):
        super().__init__(name = "Demon😈", 
                         hp= 500, 
                         damage = 70)

class Dragon(Enemy):

    def __init__(self,spell):
        super().__init__(name = "Dragon", hp = 1000, damage = 100)


def enemy_spwan():

    monster_list = [
        Slime,Goblin,Orc,Demon
        ]

    return random.choice(monster_list)()



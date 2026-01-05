import pyfiglet
class Spell:

    def __init__(self,name,damage,mp):
        self.name = name
        self.damage = damage
        self.mp = mp

    def spell_cast(self,caster,target,):
        if caster.mp < self.mp:
            print("Not enough MP!")
            return False
        caster.mp -= self.mp
        target.hp -= self.damage
        print(f"{caster.name} casted {self.name} to {target.name} ")
        print(f"-MP {self.mp}")
        return True
        
class Fireball(Spell):
    def __init__(self):
        super().__init__("Fireball 🔥", damage=30,mp=10)

class ArcaneArrow(Spell):
    def __init__(self):
        super().__init__("Arcane Arrow 🏹", damage=30,mp=30)

class ShadowBall(Spell):
    def __init__(self):
        super().__init__("Shadow Ball ⚫", damage=30,mp=10)

class ArcaneSword(Spell):
    def __init__(self):
        super().__init__("Arcane Sword ⚔️", damage=40,mp=20)

class ArcaneHammer(Spell):
    def __init__(self):
        super().__init__("Arcane Hammer 🔨", damage=40,mp=20)

class ThunderBolt(Spell):
    def __init__(self):
        super().__init__(name = "Thunder Bolt", damage = 50, mp = 25)
spell_list = [
    Fireball,
    ArcaneArrow,
    ShadowBall,
    ArcaneSword,
    ArcaneHammer,
    ThunderBolt
    ]



    

def spell_choice(choice):

    while True:
        try:
    
            if choice >= 1 and choice <= len(spell_list):
                og = choice -1 
                if not og < 0:
                    print(f"Chose {spell_list[og]().name}")
                    return int(og)
            elif choice < 1:
                    print("Error!")
            if 1 <= choice <= len(spell_list):
                return choice - 1
            else:
                raise ValueError

                
        except ValueError:
            print("Enter number from range only")
            break
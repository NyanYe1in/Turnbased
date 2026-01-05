from settings import Setting

class Item:

    def __init__(self,name,effect,icon):
        self.name = name
        self.effect = effect
        self.icon = icon
    def use_item(self,user):
        if user.hp < user.max_hp:
            user.hp += self.effect
            return True
        else:
            print("Maxed Hp")
            return False

setting = Setting()           

class HP_potion(Item):
    def __init__(self):
        super().__init__(name = "Health potion", effect = 100, icon= setting.animation_hp_potion )

class MP_potion(Item):
    def __init__(self):
        super().__init__(name = "Mana potion", effect = 20, icon= setting.animation_mana_potion )

item_list = [
    HP_potion,
    MP_potion
]

def item_choice(choice):

    while True:
        try:
    
            if choice >= 1 and choice <= len(item_list):
                og = choice -1 

                if not og < 0:
                    print(f"Chose {item_list[og]().name}")
                    return int(og)
                
            elif choice < 1:
                    print("Error!")

            if 1 <= choice <= len(item_list):
                return choice - 1
            
            else:
                raise ValueError

                
        except ValueError:
            
            print("Enter number from range only")
            break
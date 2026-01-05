import time

import pyfiglet
import sys

from random import Random
from player import Player
from enemy import Enemy,enemy_spwan
from spell import Spell,spell_list,spell_choice
from items import Item,item_list,item_choice
from settings import Setting

choices = Random()
setting = Setting()

class Turn_based:

    def __init__(self,player,enemy):
        self.player = player
        self.enemy = enemy
        self.turn = "player"
        self.is_battle_over = False

    def switch_turn(self):
        if self.turn == "player":
            self.turn = "enemy"
        else:
            self.turn = "player"
    

    def check_win(self):
        if self.enemy.hp <= 0:
            print("Enemy Defeated!☠️")
            self.is_battle_over = True
        elif self.player.hp <= 0:
            delay(len(setting.animation_death),setting.animation_death)
            print("You Died!🪦")
            self.is_battle_over = True

def things_menu(list):

        print("Choose: ")

        for i,item in enumerate(list,1):
            temp = item()
            #print(f"{i}.{temp.name} (MP: {temp.mp})") 
            print(f"{i}.{temp.name}") 
            

def health(ai):
    percentage = ai.hp/ai.max_hp
    if percentage >= 0.75:
        return setting.green_square
    elif percentage >= 0.5:
        return setting.yellow_square
    elif percentage >= 0.25:
        return setting.orange_square
    else:
        return setting.red_square
    
def delay(second,animation):

    loading_list = animation

    for i in range(second):
        time.sleep(setting.d_second)
        print(loading_list[i],end="",flush= True)  

def main():

    f = pyfiglet.figlet_format("MEOW", font="doom")
    print(f)
    start = input("Enter ❌ to start\tEnter ⭕ to quit\n")
    if start.lower() == "x":
        print("Loading",end="")
        delay(len(setting.animation_some),setting.animation_some)
        print("\n")
        p_name =input("Player name: ")
        player = Player(p_name)
        monster = enemy_spwan()
        game = Turn_based(player,monster)
        print(f"{monster.name} appeared!")

        while not game.is_battle_over:
            #
            print(f"{player.name}: ")
            print(f"{player.hp}")
            print(f"Hp {f'{health(player)}' * int(player.hp/20)}\nMp {'🟦'* int(player.mp/10)}")
            print("*" * 20)
            print(f"{monster.name}: ")
            print(f"{setting.red_square * int(monster.hp/10)}")
            print("*" * 20)

            if game.turn == "player":
                try:
                    menu = int(input("Choose :  1. Attack ⚔️  or 2. Spell 🪄  or 3. Items 🎒\n")) 
                    if menu == 1:
                        delay(len(setting.animation_slash),setting.animation_slash)
                        print("\n")
                        player.attack(monster)

                        game.check_win()
                        game.switch_turn()

                    elif menu == 2:
                        things_menu(spell_list)
                        try:
                            choice = int(input(""))
                            spell_c = spell_choice(choice)
                            spell_l = spell_list[spell_c]()
                            spell = Spell(spell_l.name,spell_l.damage,spell_l.mp)
                            success = spell.spell_cast(player,monster)
                            if success:
                                delay(4,setting.animation_moon)
                                print("\n")
                                game.check_win()
                                game.switch_turn()
                            else:
                                print("Choose another action!")
                        
                        except ValueError:
                            print("Invalid!")
                    elif menu == 3:
                        things_menu(item_list)
                        choose = int(input("\n"))
                        item_c = item_choice(choose)
                        item_lists = item_list[item_c]()
                        Item(item_lists.name,item_lists.effect,item_lists.icon).use_item(player)
                        delay(4,item_lists.icon*4)
                        print(setting.next_line)
                        print(f"Used {item_lists.icon}: {item_lists.name}")
                        print(f"➕ {item_lists.effect}")
                        game.check_win()
                        game.switch_turn()

                    else:
                        raise ValueError
                except ValueError:
                    print("Please Choose 1 and 2 only")

            else:
                print(f"{monster.name} is thinking 😵‍💫")
                delay(len(setting.animation_punch),setting.animation_punch)
                print("\n")
                monster.attack(player)
                game.check_win()
                game.switch_turn()
    elif start.lower() == "credit":
        print("Designed by Nyan Ye Lin 2026,Jan,1")

    elif start.lower() == "o":

        while True:
            try:
                sure = input("Enter Y to quit or N to go back.\n")
                if sure.lower() == "y":
                    sys.exit("Bye")
                elif sure.lower() == "n":
                    main()
                else:
                    raise ValueError
                
            except ValueError:
                print("Type Y or N only!")
                
            

if __name__ == "__main__":
    main()
        

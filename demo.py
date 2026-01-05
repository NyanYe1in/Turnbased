import pygame
import sys
from player import Player
from enemy import enemy_spwan
from spell import spell_list, Spell

# --- Initialization ---
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("MEOW - RPG")
font = pygame.font.SysFont("Arial", 22)
clock = pygame.time.Clock()

# --- Colors ---
WHITE, BLACK, GREEN, RED, BLUE = (255,255,255), (0,0,0), (0,255,0), (255,0,0), (0,100,255)

class BattleManager:
    def __init__(self):
        self.player = Player("Hero")
        self.monster = enemy_spwan()
        self.turn = "player"
        self.state = "MENU"  # States: MENU, SPELL_MENU, ANIMATING, OVER
        self.message = f"{self.monster.name} appeared!"
        self.timer = 0 # Used for delays

    def update(self):
        # Enemy Logic (if it's enemy turn and not animating)
        if self.turn == "enemy" and self.state == "MENU":
            self.timer += 1
            if self.timer > 90: # Wait 1.5 seconds (90 frames at 60fps)
                self.monster.attack(self.player)
                self.message = f"{self.monster.name} attacks!"
                self.turn = "player"
                self.timer = 0
                self.check_game_over()

    def check_game_over(self):
        if self.player.hp <= 0 or self.monster.hp <= 0:
            self.state = "OVER"
            self.message = "Battle Over! Press R to Restart"

    def draw(self):
        screen.fill(BLACK)
        
        # Draw Health Bars
        self.draw_bar(50, 450, self.player.hp, self.player.max_hp, GREEN, "HP")
        self.draw_bar(50, 480, self.player.mp, 100, BLUE, "MP") # Assuming 100 max MP
        self.draw_bar(550, 150, self.monster.hp, self.monster.max_hp, RED, f"{self.monster.name}")

        # Draw UI Messages
        text_surf = font.render(self.message, True, WHITE)
        screen.blit(text_surf, (50, 520))

        # Draw Menus
        if self.state == "MENU" and self.turn == "player":
            menu_txt = font.render("[1] Attack    [2] Spells", True, (255, 255, 0))
            screen.blit(menu_txt, (50, 550))
        
        elif self.state == "SPELL_MENU":
            for i, spell_class in enumerate(spell_list):
                s = spell_class()
                s_txt = font.render(f"[{i+1}] {s.name} ({s.mp} MP)", True, WHITE)
                screen.blit(s_txt, (50, 200 + (i * 30)))
            back_txt = font.render("[B] Back", True, RED)
            screen.blit(back_txt, (50, 400))

    def draw_bar(self, x, y, val, max_val, color, label):
        width = 200
        ratio = max(0, val / max_val)
        pygame.draw.rect(screen, (50, 50, 50), (x, y, width, 20)) # Background
        pygame.draw.rect(screen, color, (x, y, width * ratio, 20)) # Foreground
        lbl = font.render(f"{label}: {int(val)}", True, WHITE)
        screen.blit(lbl, (x, y - 25))

# --- Main Loop ---
def main():
    game = BattleManager()
    
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit(); sys.exit()
            
            if event.type == pygame.KEYDOWN:
                if game.state == "MENU" and game.turn == "player":
                    if event.key == pygame.K_1:
                        game.monster.hp -= 20 # Simple attack
                        game.message = "You used Attack!"
                        game.turn = "enemy"
                        game.check_game_over()
                    elif event.key == pygame.K_2:
                        game.state = "SPELL_MENU"
                
                elif game.state == "SPELL_MENU":
                    if event.key == pygame.K_b:
                        game.state = "MENU"
                    # Spell Selection 1-5
                    for i in range(len(spell_list)):
                        if event.key == pygame.K_1 + i:
                            spell = spell_list[i]()
                            if spell.spell_cast(game.player, game.monster):
                                game.message = f"Cast {spell.name}!"
                                game.state = "MENU"
                                game.turn = "enemy"
                                game.check_game_over()
                            else:
                                game.message = "Not enough MP!"

        game.update()
        game.draw()
        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    main()
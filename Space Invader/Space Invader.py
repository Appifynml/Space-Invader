import pygame
import random
import os
pygame.init()

WIDTH, HEIGHT = (1000, 500)
WIN = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Space Invaders!")

#BG
BG = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\background-black.png"))

#Ships
PLAYER = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_ship_yellow.png"))
RED_SHIP = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_ship_red_small.png"))
GREEN_SHIP = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_ship_green_small.png"))
BLUE_SHIP = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_ship_blue_small.png"))

#Lasers
PLAYER_LASER = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_laser_yellow.png"))
RED_SHIP_LASER = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_laser_red.png"))
GREEN_SHIP_LASER = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_laser_green.png"))
BLUE_SHIP_LASER = pygame.image.load(os.path.join("C:\\Users\\Pawan Kumar\\Documents\\Programming Files\\Python\\assets\\pixel_laser_blue.png"))

class Laser:
    def __init__(self, x, y, img) -> None:
        self.x = x
        self.y = y
        self.img = img
    
    def move(self, vel):
        self.y -= vel

    def draw(self, window):
        window.blit(self.img, (self.x, self.y))
    
    def get_width(self):
        return int(self.img.get_width())
    
    def get_height(self):
        return int(self.img.get_height())

class Ship:
    def __init__(self, x, y, img, health= 100) -> None:
        self.x = x
        self.y = y
        self.vel = 1
        self.img = img
        self.lasers = []
        self.health = health
        self.laser_img = None

    def move(self):
        self.y += self.vel

    def draw(self, window):
        window.blit(self.img, (self.x, self.y))
    
    def get_width(self):
        return int(self.img.get_width())
    
    def get_height(self):
        return int(self.img.get_height())
    
class Player(Ship):
    def __init__(self, x, y, img) -> None:
        super().__init__(x, y, img)
        self.x = x
        self.y = y
        self.vel = 5
        self.img = img
        self.lost = False
        self.laser_img = PLAYER_LASER

    def shoot(self):
        if len(self.lasers) == 0:
            self.laser = Laser(self.x, self.y, self.laser_img)
            self.lasers.append(self.laser)

def collide(obj1, obj2):
    obj1_mask = pygame.mask.from_surface(obj1.img)
    obj2_mask = pygame.mask.from_surface(obj2.img)

    offset = (obj1.x - obj2.x, obj1.y - obj2.y)
    
    if obj2_mask.overlap(obj1_mask, offset):
        return True
    return False

class Enemy(Ship):
    COLOR_MAP = {
        "red": (RED_SHIP, RED_SHIP_LASER),
        "blue": (BLUE_SHIP, BLUE_SHIP_LASER),
        "green": (GREEN_SHIP, GREEN_SHIP_LASER)
    }
    def __init__(self, x, y, color) -> None:
        super().__init__(x, y, color)
        self.x = x
        self.y = y
        self.color = color
        self.img, self.laser_img = self.COLOR_MAP.get(self.color)

    def shoot(self):
        if len(self.lasers) == 0:
            self.laser = Laser(self.x - 25, self.y, self.laser_img)
            self.lasers.append(self.laser)

def main():
    run = True
    level = 0
    lives = 5
    enemies = []
    wave_length = 0
    enemy_laser_vel = 5
    player_laser_vel = 8.5
    player = Player(WIDTH//2 - 50, HEIGHT - 130, PLAYER)
    main_font = pygame.font.SysFont("comicsansms", 40, bold= True, italic= True)
    lost_font = pygame.font.SysFont("comicsansms", 150, bold= True, italic= True)

    def draw(window, player, level, main_font, lost_font):
        level_font = main_font.render(f"LEVEL: {level}", True, ((255, 255, 255)))
        __lost_font = lost_font.render("YOU LOST!", True, ((255, 255, 255)))
        lives_font = main_font.render(f"LIVES: {lives}", True, ((255, 255, 255)))

        window.blit(level_font, (10, 10))
        window.blit(lives_font, (WIDTH - int(lives_font.get_width() + 20), 10))

        if player.health <= 0 or lives <= 0:
            player.lost = True
            window.blit(__lost_font, (WIDTH//2 - __lost_font.get_width() + 450, HEIGHT//2 - 100))

        for enemy in enemies:
            enemy.draw(window)
            if collide(enemy, player):
                player.health -= 10
                enemies.remove(enemy)
            
            for laser in player.lasers:
                laser.draw(window)
                if collide(enemy, laser):
                    enemies.remove(enemy)
                    player.lasers.remove(laser)

            for laser in enemy.lasers:
                laser.draw(window)
                if collide(player, laser):
                    enemy.lasers.remove(laser)

        player.draw(window)

    while run:
        WIN.blit(BG, (0, 0))
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
        
        pygame.draw.rect(WIN, (255, 0, 0), (player.x, player.y + player.get_height() + 5, 100, 10)) #RED
        pygame.draw.rect(WIN, (0, 255, 0), (player.x, player.y + player.get_height() + 5, player.health, 10)) #GREEN

        if player.lost != True:
            key = pygame.key.get_pressed()
            if key[pygame.K_RIGHT] and player.x < WIDTH - player.get_width():
                player.x += player.vel
            if key[pygame.K_LEFT] and player.x > player.get_width() - 100:
                player.x -= player.vel
            if key[pygame.K_UP] and player.y > player.get_height() - 110:
                player.y -= player.vel
            if key[pygame.K_DOWN] and player.y < HEIGHT - player.get_height() - 20:
                player.y += player.vel
            if key[pygame.K_RCTRL]:
                player.shoot()

            if len(enemies) == 0:
                level += 1
                wave_length += 1
                for i in range(wave_length):
                    enemy = Enemy(random.randrange(70, WIDTH - 80), random.randrange(-1600, -400), random.choice(("red", "green", "blue")))
                    enemies.append(enemy)
                enemy.vel += 0.25

            for enemy in enemies[:]:
                enemy.move()
                if enemy.y > HEIGHT - enemy.get_height():
                    lives -= 1
                    enemies.remove(enemy)
                
                if enemy.y >= random.randrange(0, HEIGHT):
                    enemy.shoot()

                for laser in enemy.lasers[:]:
                    laser.move(-enemy_laser_vel)
                    if collide(player, laser):
                        player.health -= 5

            for laser in player.lasers[:]:
                laser.move(player_laser_vel)
                if laser.y <= -30:
                    player.lasers.remove(laser)
        
        draw(WIN, player, level, main_font, lost_font, run)
        pygame.display.update()

if __name__ == "__main__":
    main()
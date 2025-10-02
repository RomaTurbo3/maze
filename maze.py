from pygame import *

mixer.init()
font.init()

clock = time.Clock()
FPS = 60

window = display.set_mode((1280,720))
display.set_caption('Maze')

background = transform.scale(image.load('background.jpg'), (1280, 720))

mixer.music.load('jungles.ogg')
mixer.music.play()

kick = mixer.Sound('kick.ogg')
money = mixer.Sound('money.ogg')

game = True

finish1 = False
finish2 = True
finish3 = True

front = font.Font(None, 120)
button_font = font.Font(None, 50)
WIN = front.render('YOU WIN!', True, (255, 215, 0))
LOSE = front.render('YOU LOSE!', True, (255, 0, 0))

class Button:
    def __init__(self, x, y, width, height, text):
        self.rect = Rect(x, y, width, height)
        self.image = Surface((width, height))
        self.image.fill((50, 150, 50))
        text = button_font.render(text, True, (255, 255, 255))
        text_rect = text.get_rect(center=(width//2, height//2))
        self.image.blit(text, text_rect)
    
    def draw(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
    
    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, speed, x, y):
        super().__init__()
        self.image = transform.smoothscale(image.load(player_image), (70, 70))
        self.speed = speed
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def collide_r(self, second_obc):
        return sprite.collide_rect(self, second_obc)

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        old_x, old_y = self.rect.x, self.rect.y

        keys_pressed = key.get_pressed()
        if keys_pressed[K_w] and self.rect.y > 5:
                self.rect.y -= self.speed
            
        if keys_pressed[K_s] and self.rect.y < 720 - 70:
                self.rect.y += self.speed
            
        if keys_pressed[K_a] and self.rect.x > 5:
                self.rect.x -= self.speed
            
        if keys_pressed[K_d] and self.rect.x < 1280 - 70:
                self.rect.x += self.speed

        for wall in walls1:
            if sprite.collide_rect(self, wall):
                self.rect.x, self.rect.y = old_x, old_y 
                break

class Enemy(GameSprite):
    def update(self):
        if self.rect.x <= 1050:
            self.direction = 'right'
        if self.rect.x >= 1210:
            self.direction = 'left'

        if self.direction == 'left':
            self.rect.x -= self.speed
        else:
            self.rect.x += self.speed

class Wall(sprite.Sprite):
    def __init__(self, color_1, color_2, color_3, x, y, width, height):
        self.width = width
        self.height = height
        self.image = Surface((self.width, self.height))
        self.image.fill((color_1, color_2, color_3))
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

def reset_game():
    global hero, enemy, gold, finish1
    hero = Player('hero.png', 5, 50, 620)
    enemy = Enemy('cyborg.png', 2, 1210, 300)
    gold = GameSprite('treasure.png', 0, 1190, 620)
    finish1 = False
    mixer.music.play()

def level2():
    global hero, enemy, gold, finish2
    hero = Player('hero.png', 5, 50, 620)
    enemy = Enemy('cyborg.png', 2, 1210, 300)
    gold = GameSprite('treasure.png', 0, 1190, 620)
    finish2 = False
    mixer.music.play()

restart_button = Button(540, 400, 200, 80, 'RESTART')
next_level = Button(540, 500, 200, 80, 'Next Level')

hero = Player('hero.png', 5, 50, 620)
enemy = Enemy('cyborg.png', 2, 1210, 300)
gold = GameSprite('treasure.png', 0, 1190, 620)

walls1 = [
    # Границы карты
    Wall(0, 215, 100, 0, 0, 1280, 10),
    Wall(0, 215, 100, 0, 710, 1280, 10),
    Wall(0, 215, 100, 0, 0, 10, 720),
    Wall(0, 215, 100, 1270, 0, 10, 720),

    # Стены
    Wall(0, 215, 100, 160, 300, 10, 420),
    Wall(0, 215, 100, 160, 200, 700, 10),
    Wall(0, 215, 100, 860, 150, 10, 60),
    Wall(0, 215, 100, 860, 150, 300, 10),
    Wall(0, 215, 100, 1100, 10, 10, 140),
    Wall(0, 215, 100, 160, 130, 10, 70),
    Wall(0, 215, 100, 430, 0, 10, 100),
    Wall(0, 215, 100, 0, 500, 80, 10),
    Wall(0, 215, 100, 300, 500, 500, 10),
    Wall(0, 215, 100, 300, 500, 10, 210),
    Wall(0, 215, 100, 1050, 300, 10, 410),
    Wall(0, 215, 100, 500, 300, 10, 100),
    Wall(0, 215, 100, 700, 200, 10, 100),
    Wall(0, 215, 100, 700, 400, 10, 100),
    Wall(0, 215, 100, 750, 500, 10, 100),
]

walls2 = [

]

win = False

while game:
    for events in event.get():
        if events.type == QUIT:
            game = False
        if events.type == MOUSEBUTTONDOWN and events.button == 1 and finish1:
            if restart_button.is_clicked(events.pos):
                reset_game()
            if next_level.is_clicked(events.pos):
                level2()

    if not finish1:
        window.blit(background, (0, 0))
        hero.update()
        hero.reset()
        enemy.update()
        enemy.reset()
        gold.reset()

        for wall in walls1:
            wall.draw_wall() 

        if hero.collide_r(enemy):
            finish1 = True
            kick.play()
            window.blit(LOSE, (405, 325))
        
        if hero.collide_r(gold):
            finish1 = True
            money.play()
            window.blit(WIN, (450, 325))
            win = True
    
    elif win:
        restart_button.draw()
        next_level.draw()
    
    else:
        restart_button.draw()

    if not finish2:
        window.blit(background, (0, 0))
        hero.update()
        hero.reset()
        enemy.update()
        enemy.reset()
        gold.reset()

        for wall in walls2:
            wall.draw_wall() 

        if hero.collide_r(enemy):
            finish1 = True
            kick.play()
            window.blit(LOSE, (405, 325))
        
        if hero.collide_r(gold):
            finish1 = True
            money.play()
            window.blit(WIN, (450, 325))

    clock.tick(FPS)
    display.update()
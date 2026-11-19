import pygame, random
pygame.init()
width,height = 700,500
running = True
screen = pygame.display.set_mode((width,height))
bg = pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\Background.png")
bgscaled = pygame.transform.scale(bg , (width,height))
clock = pygame.time.Clock()
class Bat(pygame.sprite.Sprite):
    def __init__(self,batposx,batposy):
        super().__init__()
        self.image = pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\pingpong_sprite\bat.webp")
        self.image = pygame.transform.scale(self.image,(100,100))
        self.rect = self.image.get_rect(center = (batposx,batposy))
        self.batmask = pygame.mask.from_surface(self.image)
        self.batspeed = 10
    def moveright(self,rightkeypressed):
        if rightkeypressed == True and self.rect.x <= width -100:
            self.rect.x += self.batspeed
    def moveleft(self,leftkeypressed):
        if leftkeypressed == True and self.rect.x >= 0:
            self.rect.x -=self.batspeed
    def update(self):
        keys = pygame.key.get_pressed()
        self.moveright(keys[pygame.K_RIGHT])
        self.moveleft(keys[pygame.K_LEFT])

class Ball(pygame.sprite.Sprite):
    def __init__(self,ballx,bally,):
        super().__init__()
        self.image = pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\pingpong_sprite\ball, earth.webp")
        self.image = pygame.transform.scale(self.image,(50,50))
        self.rect = self.image.get_rect(center = (ballx,bally))
        self.ballmask = pygame.mask.from_surface(self.image)
        self.velX = random.randint(-5,5)
        self.velY = random.randint(-5,5)
    def move(self):
        self.rect.x +=self.velX
        self.rect.y +=self.velY
        if self.rect.x >= width-50 or self.rect.x < 0:
            self.velX = -self.velX
        if self.rect.y >= height-50 or self.rect.y < 0:
            self.velY = -self.velY

    def update(self):
        self.move()

bat1 = Bat(width//2,height -50)

ballgroup = pygame.sprite.Group()

for i in range(3):
    ball = Ball(random.randint(50,width-50),random.randint(50,100))
    ballgroup.add(ball)


group1= pygame.sprite.Group()

group1.add(bat1)
font = pygame.font.Font(None, 35)
score = 0

while running:
    clock.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    collidingball = pygame.sprite.spritecollide(bat1,ballgroup,False,pygame.sprite.collide_mask)
    if collidingball:
        for ball in collidingball:
            ball.velY = -ball.velY
    screen.blit(bgscaled,(0,0))
    renderfont = font.render(f"SCORE : {score}", False, "Black")
    screen.blit(renderfont,(10,10))
    group1.draw(screen)
    group1.update()
    ballgroup.draw(screen)
    ballgroup.update()
    pygame.display.update()
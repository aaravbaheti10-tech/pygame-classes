import pygame
pygame.init()


width = 1000
height = 700
bg = pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\Background.png")
bgscaled = pygame.transform.scale(bg,(width,height))
screen = pygame.display.set_mode((width,height))

running = True

class Platform(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((175,30))
        self.image.fill("white")
        self.rect = self.image.get_rect(center = (width//2,height-20))
    def move(self):
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and self.rect.x>0:
            self.rect.x -= 20

        if keys[pygame.K_RIGHT] and self.rect.x<width-150:
            self.rect.x += 20

    def update(self):
        self.move()

class Ball(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\ball.png")
        self.image = pygame.transform.scale(self.image,(50,50))
        self.rect = self.image.get_rect(center = (width//2,height-150))
        self.velx = 5
        self.vely = 5
    def move(self):

        self.rect.x+=self.velx
        self.rect.y+=self.vely
        
    def update(self):
        self.move()

ball = Ball()
platform = Platform()

platformg = pygame.sprite.Group()
ballg = pygame.sprite.Group()

platformg.add(platform)
ballg.add(ball)

tick = pygame.time.Clock()
while running:
    tick.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    
    screen.fill("black")

    platformg.draw(screen)
    ballg.draw(screen)

    ballg.update()
    platformg.update()

    #screen.blit(bgscaled,(0,0))
    pygame.display.update()
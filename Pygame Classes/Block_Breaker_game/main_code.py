import pygame
pygame.init()


font = pygame.font.Font(None,35)
score = 0
lives = 7
hit_sound = pygame.mixer.Sound(r"C:\Users\aarav\Desktop\Python\Pygame Classes\Block_Breaker_game\hit_sound.wav")
width = 1000
height = 700
bg = pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\Background.png")
bgscaled = pygame.transform.scale(bg,(width,height))
screen = pygame.display.set_mode((width,height))

pygame.mixer.music.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\Block_Breaker_game\bg_game.mp3")
pygame.mixer.music.play(-1)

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
        self.velx = 4
        self.vely = 6
    def move(self): 

        self.rect.x+=self.velx
        self.rect.y+=self.vely
         
        if self.rect.bottom>=height or self.rect.top<=0:
            self.vely =-self.vely
        if self.rect.right>=width or self.rect.left<=0:
            self.velx = -self.velx
    def update(self):
        self.move()
        self.lose_live()

    def lose_live(self):
        global lives
        if self.rect.bottom >= height:
            lives-=1

class Brick(pygame.sprite.Sprite):

    def __init__(self,x,y):
        super().__init__()
        self.image = pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\brick.png")
        self.image = pygame.transform.scale(self.image,(100,50))
        self.rect = self.image.get_rect( topleft = (x,y))

ball = Ball()
platform = Platform()

brickg = pygame.sprite.Group()
platformg = pygame.sprite.Group()
ballg = pygame.sprite.Group()

for i in range(5):
    for j in range(8):
        brick = Brick(50+j*(120),50+i*(80))
        brickg.add(brick)

brickg.add(brick)
platformg.add(platform)
ballg.add(ball)

tick = pygame.time.Clock()
while running:
    tick.tick(60)
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    renderfont_score = font.render(f"Score: {score}",False,"White")
    renderfont_lives = font.render(f"Lives: {lives}",False,"White")


    if pygame.sprite.spritecollide(ball,brickg,True):
        ball.vely = -ball.vely
        hit_sound.play()
        score+=100
 #       if ball.rect.top>=brick.rect.bottom:
 #          ball.vely = -ball.vely
    
    if pygame.sprite.spritecollide(platform,ballg,False):
        ball.vely = -ball.vely
        hit_sound.play()
        score+=50

    if lives == 0:
        running = False


    screen.fill("black")

    platformg.draw(screen)
    ballg.draw(screen)
    brickg.draw(screen)
    screen.blit(renderfont_score,(0,0))
    screen.blit(renderfont_lives,(width-100,0))
    ballg.update()
    platformg.update()

    #screen.blit(bgscaled,(0,0))
    pygame.display.update()
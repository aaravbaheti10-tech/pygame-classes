import pygame,random 
pygame.init()
colorlist = ["RED","BLUE","YELLOW","PINK","GREEN"]
width = 1000
lenght = 500
RectX = 500
RectY = 250
RectW = 100
RectH = 100
circleX = 200
circleY = 90
circleR = 50
speedX = 5
speedY = 5
score = 0
lives = 3
Font = pygame.font.Font(None,30)
rect2 = pygame.Rect(circleX,circleY,30,30)
rect1 = pygame.Rect(480, 480, RectW, RectH)
screen = pygame.display.set_mode((width,lenght))
bg= pygame.image.load(r"C:\Users\aarav\Desktop\Python\Pygame Classes\Background.png")
bgscaled = pygame.transform.scale(bg,(width,lenght))
clock = pygame.time.Clock()
FPS = 60
running = True 

while running:
    clock.tick(FPS)
    for event in pygame.event.get():
        if event.type == pygame.QUIT or lives == 0 :
            running = False
        if event.type == pygame.KEYDOWN:
            pass
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and rect1.x > 0:
        rect1.x -= 20
    if keys[pygame.K_RIGHT] and rect1.x <width -RectW:
        rect1.x += 20
    rect2.x +=speedX
    rect2.y += speedY
    if rect2.y > lenght or rect2.y <= 25:
        speedY = -speedY
        if rect2.y >=lenght:
            lives -=1
    if rect2.x > width or rect2.x <= 25:
        speedX = -speedX
    if rect1.colliderect(rect2):
        speedY = -speedY
        score += 1
    renderscore = Font.render(f"Score : {score}",False,"black")
    renderlives = Font.render(f"lives : {lives}",False,"black")
    # screen.fill(random.choice(colorlist))
    screen.blit(bgscaled,(0,0))
    screen.blit(renderscore,(0,0))
    screen.blit(renderlives,(width-110,0))
    pygame.draw.rect(screen,"red",rect1)
    pygame.draw.rect(screen,"yellow",rect2)
    pygame.display.update()
                # if event.key == pygame.K_RIGHT:
                #     RectX += 20
                # if event.key == pygame.K_LEFT:
                #     RectX -= 20
                # if event.key == pygame.K_UP:
                #     RectY -= 20
                # if event.key == pygame.K_DOWN:
                #     RectY += 20
                # if event.key == pygame.K_w:
                #     circleY -= 20
                # if event.key == pygame.K_s:
                #     circleY += 20
                # if event.key == pygame.K_a:
                #     circleX -= 20
                # if event.key == pygame.K_d:
                #     circleX += 20
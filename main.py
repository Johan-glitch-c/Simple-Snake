import pygame
from random import randrange

RES=800
SIZE=50
fps=5
x,y=randrange(0,RES,SIZE),randrange(0,RES,SIZE)
apple=randrange(0,RES,SIZE),randrange(0,RES,SIZE)
dirs={'w':True,'s':True,'a':True,'d':True}
lenght=1
score=0
snake=[(x,y)]
dx,dy=0,0

pygame.init()
screen=pygame.display.set_mode([RES,RES])
img=pygame.image.load('1.jpg').convert()
img = pygame.transform.scale(img, (RES, RES))
font_screen=pygame.font.SysFont("Arial",26,bold=True)
font_end=pygame.font.SysFont("Arial",66,bold=True)
clock=pygame.time.Clock()
while True:
    screen.blit(img,(0,0))
    [(pygame.draw.rect(screen,pygame.Color("green"),(i,j,SIZE-2,SIZE-2))) for i,j in snake]
    pygame.draw.rect(screen,pygame.Color("red"),(*apple,SIZE,SIZE))
    rent_score=font_screen.render(f"SCORE:{score}",1,pygame.Color("orange"))
    screen.blit(rent_score,(5,5))

    x+=dx*SIZE
    y+=dy*SIZE
    snake.append((x,y))
    snake=snake[-lenght:]
    if snake[-1]==apple:
        apple=randrange(0,RES,SIZE),randrange(0,RES,SIZE)
        lenght+=1
        score+=1
        fps+=1

    if x<0 or x>RES - SIZE or y<0 or y>RES-SIZE or len(snake)!=len(set(snake)):
        while True:
            render_end=font_end.render("GAME OVER",1,pygame.Color("orange"))
            screen.blit(render_end,(RES//2 - 150, RES//3))
            pygame.display.flip()
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    exit()


    pygame.display.flip()
    clock.tick(fps)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            exit()

    key=pygame.key.get_pressed()
    if key[pygame.K_w] and dirs['w']:
        dx,dy=0,-1
        dirs = {'w': True, 's': False, 'a': True, 'd': True}
    if key[pygame.K_s] and dirs['s']:
        dx,dy=0,1
        dirs = {'w': False, 's': True, 'a': True, 'd': True}
    if key[pygame.K_a] and dirs['a']:
        dx,dy=-1,0
        dirs = {'w': True, 's': True, 'a': True, 'd': False}
    if key[pygame.K_d] and dirs['d']:
        dx,dy=1,0
        dirs = {'w': True, 's': True, 'a': False, 'd': True}
import pygame
pygame.init()

okno = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Moje hra")

bezi = True
hodiny = pygame.time.Clock()
x = 50
y = 550
rychlost_y = 0
gravitace = 0.5


while bezi:
    for udalost in pygame.event.get():
        if udalost.type == pygame.QUIT:
            bezi = False

    klavesy = pygame.key.get_pressed()
    if klavesy[pygame.K_RIGHT]:
        x = x + 5
    if klavesy[pygame.K_LEFT]:
        x = x - 5
    if klavesy[pygame.K_SPACE] and y >= 550:
        rychlost_y = -12

    rychlost_y = rychlost_y + gravitace
    y = y + rychlost_y


    

    if x > 750:
        x = 750
    if x < 0:
        x = 0
    if y > 550:
        y = 550
        rychlost_y = 0
    if y < 0:
        y = 0

  


    okno.fill((30, 30, 40))
    plosina_1 = {"x": 300, "y":500, "sirka": 200, "vyska":20}
    pygame.draw.rect(okno, (100, 200, 100),(plosina_1["x"], plosina_1["y"], plosina_1["sirka"], plosina_1["vyska"]))

    if rychlost_y >0 and x>=300 and y>= 500:
        rychlost_y = 0
        x = 350
        y = 450

    
    pygame.draw.rect(okno, (255, 50, 50), (x, y, 50, 50))
    pygame.display.flip()
    hodiny.tick(60)





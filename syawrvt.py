import pygame

pygame.init()
screen = pygame.display.set_mode((400, 300))
done = False

while not done:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            done = True
    pygame.draw.rect (screen, (0,125,255), (30, 30, 60, 60))
    pygame.draw.circle (screen, (250, 50, 50), (200, 150), 40)
    pygame.draw.circle (screen, (0,255,0), (300, 150), 80, 4)
    pygame.display.flip()
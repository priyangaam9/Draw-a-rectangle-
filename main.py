#Write a program to create a Pygame window with a rectangle in it. 
# Keep the background colour as - black RGB(0,0,0) and color of the 
# rectangle as blue (0, 125, 255). Position the rectangle anywhere on the screen. 
# Try changing the values of top, left, height and width 
# to see how the position and size of the rectangle changes.

import pygame
pygame.init()
window = pygame.display.set_mode((500,500))
pygame.display.set_caption("Draw a rectangle")
running = True 
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    pygame.draw.rect(window, (0, 125, 255), pygame.Rect(100, 100, 200, 300))
    pygame.display.flip()
pygame.quit()

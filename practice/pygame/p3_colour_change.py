"""
🔴 HARD · Exercise P3: Colour change
Task: the background changes to a random colour each time you press SPACE.

1. Copy the code from 03-PRACTICE.md, Exercise P3, below this box, and read "How it works".
2. Run it (terminal in the practice/pygame folder):
       python p3_colour_change.py
   Close the window to stop.
3. "Your turn": add the R / G / B keys from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""


# Put the code from the guide here.
import random
import pygame

pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("P3 - Colour Change - Press SPACE")
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 48)

# Start with dark background
bg_color = (30, 30, 46)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:
            # Main task: SPACE = random colour
            if event.key == pygame.K_SPACE:
                bg_color = (random.randint(0, 255), random.randint(0, 255), random.randint(0, 255))

            # Your turn: R / G / B keys
            if event.key == pygame.K_r:
                bg_color = (255, 0, 0)  # Red
            if event.key == pygame.K_g:
                bg_color = (0, 255, 0)  # Green
            if event.key == pygame.K_b:
                bg_color = (0, 0, 255)  # Blue

    screen.fill(bg_color)

    text = font.render("Press SPACE for random colour", True, (255, 255, 255))
    screen.blit(text, text.get_rect(center=(400, 300)))

    text2 = font.render("R = Red  G = Green  B = Blue", True, (255, 255, 255))
    screen.blit(text2, text2.get_rect(center=(400, 350)))

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
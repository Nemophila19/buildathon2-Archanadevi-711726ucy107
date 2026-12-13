"""
🟢 EASY · Exercise P1: Bouncing ball
Task: a ball moves diagonally and BOUNCES off all 4 walls.

1. TYPE the code from 03-PRACTICE.md, Exercise P1, below this box (replace the line that says so).
2. Run it (terminal in the practice/pygame folder):
       python p1_bounce.py
   Close the window to stop.
3. "Your turn": make the change from the guide, so this file shows YOUR work.
4. Push your practice (see the end of 03-PRACTICE.md).
"""
import pygame


# Setup
pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("P1 - Bouncing Ball")
clock = pygame.time.Clock()

# Ball settings - YOUR WORK: I changed color & speed
ball_x, ball_y = 400, 300
ball_radius = 30
ball_color = (255, 105, 180)  # Pink - my change!
speed_x, speed_y = 5, 4  # Diagonal movement

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Move ball diagonally
    ball_x += speed_x
    ball_y += speed_y

    # Bounce off left / right walls
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
        speed_x = -speed_x

    # Bounce off top / bottom walls
    if ball_y - ball_radius <= 0 or ball_y + ball_radius >= HEIGHT:
        speed_y = -speed_y

    # Draw
    screen.fill((20, 20, 40))  # Dark background
    pygame.draw.circle(screen, ball_color, (ball_x, ball_y), ball_radius)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
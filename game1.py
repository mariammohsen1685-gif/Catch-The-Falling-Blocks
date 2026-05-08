import pygame
import random
import sys

pygame.init()
pygame.mixer.init()
sound = pygame.mixer.Sound("catch.mp3")
w,h = 600 , 600
screen = pygame.display.set_mode((w,h))
pygame.display.set_caption("Catch The Falling Blocks")
WHT , BLU , RED , BLK = (255,255,255),(0,200,255),(255,0,0),(0,0,0)
clock = pygame.time.Clock()
font = pygame.font.SysFont(None , 36)
paddle = pygame.Rect(w // 2 - 60, h - 20, 120, 10)
block = pygame.Rect(random.randint(0, w-20) , 0 , 20 ,20)
b_speed = 5
score = 0
run = True
while run:
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and paddle.left > 0:
        paddle.move_ip(-8 , 0)

    if keys[pygame.K_RIGHT] and paddle.right < w:
        paddle.move_ip(8 , 0)

    block.y += b_speed

    if block.colliderect(paddle):
        sound.play()
        block.y = 0
        block.x = random.randint(0 , w-20)
        score += 1
        b_speed += 0.5

    if block.y > h:
        game_over = font.render(f"Game Over ! Final score : {score}",True , RED)
        screen.blit(game_over , (w // 2 - 150 , h //2))
        pygame.display.flip()
        pygame.time.wait(2000)

        run = False
    screen.fill(BLK)


    pygame.draw.rect(screen , WHT , paddle)
    pygame.draw.rect(screen , BLU , block)

    score_text = font.render(f"Score : {score}",True , WHT)
    screen.blit(score_text , (10,10))
    pygame.display.flip()
    clock.tick(60)
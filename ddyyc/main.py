#!
import pygame
import sys
import random
import asyncio

async def main():
    pygame.init()

    screen_width = 800
    screen_height = 600
    screen = pygame.display.set_mode((screen_width, screen_height))
    clock = pygame.time.Clock()

    player = pygame.Rect((340, 50, 100, 100))
    e1 = pygame.Rect((0, 5, 100, 100))

    background = pygame.image.load('./img/New Piskel-1.png (1)-1.png (1).png').convert_alpha()
    scaled_background = pygame.transform.scale(background, (screen_width, screen_height))
    background2 = pygame.image.load('./img/NewPiskel.gif').convert_alpha()
    scaled_background2 = pygame.transform.scale(background2, (screen_width, screen_height))

    bg = (50, 50, 50)
    run = True

    # Move scores outside the loop so they persist
    red_score = 0
    black_score = 0

    font = pygame.font.SysFont("Arial", 30)

    while run:
        screen.fill(bg)
        screen.blit(scaled_background2, (0, 0))
        screen.blit(scaled_background, (0, 0))
        pygame.draw.rect(screen, (255, 0, 0), player)
        pygame.draw.rect(screen, (0, 0, 0), e1)

        player.y = 185

        key = pygame.key.get_pressed()

        if key[pygame.K_a]:
            player.move_ip(-1, 0)
        elif key[pygame.K_d]:
            player.move_ip(1, 0)

        if key[pygame.K_RIGHT]:
            e1.move_ip(1, 0)
        elif key[pygame.K_LEFT]:
            e1.move_ip(-1, 0)

        if e1.x in range(player.x - 20, player.x + 20) and key[pygame.K_SPACE]:
            b_win_screen = pygame.image.load('./img/New Piskel-1.png (12).png').convert_alpha()
            scaled_b_win = pygame.transform.scale(b_win_screen, (screen_width, screen_height))
            screen.blit(scaled_b_win, (0, 0))
            black_score += 1
            text2 = font.render(f"Score: {black_score}", True, (0, 0, 0))
            screen.blit(text2, (8, 8))

        elif (e1.x > screen_width or e1.x < 0) and key[pygame.K_SPACE]:
            g_win_screen = pygame.image.load('./img/New Piskel-1.png (11).png').convert_alpha()
            scaled_g_win = pygame.transform.scale(g_win_screen, (screen_width, screen_height))
            screen.blit(scaled_g_win, (0, 0))
            red_score += 1
            text = font.render(f"Score: {red_score}", True, (0, 0, 0))
            screen.blit(text, (8, 8))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False

        pygame.display.update()
        clock.tick(60)
        await asyncio.sleep(0)

    pygame.quit()
    sys.exit()

# Must be last line!
asyncio.run(main())

import pygame
import subprocess
import sys

pygame.init()
font = pygame.font.SysFont('arial', 40)
small = pygame.font.SysFont('arial', 22)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

def menu():
    screen = pygame.display.set_mode((640, 480))
    pygame.display.set_caption("Snake Game - Menu")
    clock = pygame.time.Clock()

    while True:
        screen.fill(BLACK)
        title = font.render("Snake Game", True, WHITE)
        option1 = font.render("1. Play with AI", True, WHITE)
        option2 = font.render("2. Play Manually", True, WHITE)
        optionq = font.render("Q. Quit", True, WHITE)
        hint = small.render("Controls: P=Pause, R=Restart, ESC=Quit", True, WHITE)

        screen.blit(title, (220, 100))
        screen.blit(option1, (200, 200))
        screen.blit(option2, (200, 260))
        screen.blit(optionq, (200, 320))
        screen.blit(hint, (140, 380))

        pygame.display.flip()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_1:
                    pygame.quit()   # close menu window
                    subprocess.run([sys.executable, "agent.py"])   # run AI mode
                    return  # exit menu after game ends
                elif event.key == pygame.K_2:
                    pygame.quit()
                    subprocess.run([sys.executable, "manual_game.py"])  # run manual mode
                    return
                elif event.key in [pygame.K_q, pygame.K_ESCAPE]:
                    pygame.quit()
                    sys.exit()

        clock.tick(30)

if __name__ == "__main__":
    menu()


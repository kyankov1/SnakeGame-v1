import pygame
from snake_game.settings import BACKGROUND_COLOR
from snake_game.highscore import load_highscores, get_best_score

def start_menu(WIN, assets) -> str | None:    #Начално меню
    APP_WIDTH, APP_HEIGHT = WIN.get_size()
    font = pygame.font.Font(assets["FONT_DIR"], 72)
    small = pygame.font.Font(assets["FONT_DIR"], 28)

    name = ""
    run = True
    clock = pygame.time.Clock()

    highscore_list = load_highscores()
    best_name, best_score = get_best_score()

    while run:
        clock.tick(30)
        WIN.fill(BACKGROUND_COLOR)

        title = font.render("SNAKE", True, (0, 200, 0))
        WIN.blit(title, (APP_WIDTH//2 - title.get_width()//2, 80))

        hs = small.render(f"Highscore: {best_name} - {best_score}", True, (255,255,255))
        WIN.blit(hs, (APP_WIDTH//2 - hs.get_width()//2, 150))

        prompt = small.render("Enter your name:", True, (255,255,255))
        WIN.blit(prompt, (APP_WIDTH//2 - prompt.get_width()//2, 220))

        name_text = font.render(name or "_", True, (255,255,255))
        WIN.blit(name_text, (APP_WIDTH//2 - name_text.get_width()//2, 260))

        hint = small.render("Press ENTER to start", True, (180,180,180))
        WIN.blit(hint, (APP_WIDTH//2 - hint.get_width()//2, 330))

        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                quit()

            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN and name:
                    return name
                elif event.key == pygame.K_BACKSPACE:
                    name = name[:-1]
                elif len(name) < 10 and event.unicode.isprintable():
                    name += event.unicode

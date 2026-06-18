import pygame
import sys
import os

from settings import *
from player import Player
from level import load_level
from camera import Camera
pygame.init()

# ОКНО

screen = pygame.display.set_mode((WIDTH, HEIGHT))

pygame.display.set_caption("The duty of Slime")
icon = pygame.image.load("game/assets/slime.png").convert_alpha()
pygame.display.set_icon(icon)

clock = pygame.time.Clock()

# ЗАГРУЗКА ТЕКСТУР

background_img = pygame.image.load("game/assets/background.png").convert()

menu_bg = pygame.image.load("game/assets/menu_background.png").convert()

pause_bg = pygame.image.load("game/assets/pause_background.png").convert()

victory_bg = pygame.image.load("game/assets/victory_background.png").convert()

slime_img = pygame.image.load("game/assets/slime.png").convert_alpha()

platform_img = pygame.image.load("game/assets/platform.png").convert_alpha()

spikes_img = pygame.image.load("game/assets/spikes.png").convert_alpha()

exit_img = pygame.image.load("game/assets/exit.png").convert_alpha()

wife_img = pygame.image.load("game/assets/wife.png").convert_alpha()

daughter_img = pygame.image.load("game/assets/daughter.png").convert_alpha()

# МАСШТАБ

background_img = pygame.transform.scale(background_img,(WIDTH, HEIGHT))

menu_bg = pygame.transform.scale(menu_bg,(WIDTH, HEIGHT))

pause_bg = pygame.transform.scale(pause_bg,(WIDTH, HEIGHT))

victory_bg = pygame.transform.scale(victory_bg,(WIDTH, HEIGHT))

# ШРИФТЫ

title_font = pygame.font.SysFont(None,90)

font = pygame.font.SysFont(None,50)

small_font = pygame.font.SysFont(None,36)

# СОХРАНЕНИЯ

def save_progress(level):
    with open(SAVE_FILE,"w",encoding="utf-8") as file:
        file.write(str(level))


def load_progress():
    if not os.path.exists(SAVE_FILE):
        return 0

    try:
        with open(SAVE_FILE,"r",encoding="utf-8") as file:
            return int(file.read().strip())
    except:
        return 0

# КНОПКИ

class Button:
    def __init__(self,x,y,width,height,text):
        self.rect = pygame.Rect(x,y,width,height)
        self.text = text

    def draw(self):
        pygame.draw.rect(screen,(60, 60, 60),self.rect,border_radius=10)
        pygame.draw.rect(
            screen,(255, 255, 255),self.rect,3,border_radius=10)

        text_surface = font.render(self.text,True,(255, 255, 255))

        screen.blit(text_surface,(self.rect.centerx- text_surface.get_width() // 2,self.rect.centery- text_surface.get_height() // 2))

    def clicked(self, pos):
        return self.rect.collidepoint(pos)
    
# КНОПКИ ГЛАВНОГО МЕНЮ

play_button = Button(WIDTH // 2 - 150,280,300,70,"Играть")

continue_button = Button(WIDTH // 2 - 150,380,300,70,"Продолжить")

quit_button = Button(WIDTH // 2 - 150,480,300,70,"Выход")

# КНОПКИ ПАУЗЫ

pause_continue = Button(WIDTH // 2 - 150,240,300,70,"Продолжить")

pause_restart = Button(WIDTH // 2 - 150,340,300,70,"Заново")

pause_exit = Button(WIDTH // 2 - 150,440,300,70,"Выход")

# СОСТОЯНИЯ ИГРЫ

STATE_MENU = 0
STATE_GAME = 1
STATE_VICTORY = 2

game_state = STATE_MENU

paused = False

# ДАННЫЕ УРОВНЯ

current_level = 0

player = None

platforms = []

spikes = []

exit_rect = None

wife_pos = None

daughter_pos = None

level_width = WIDTH

camera = Camera()

# ЗАГРУЗКА УРОВНЯ

def start_level(level_index):

    global player
    global platforms
    global spikes
    global exit_rect
    global wife_pos
    global daughter_pos
    global level_width

    path = (f"game/levels/level{level_index + 1}.json")
 
    (
        player,
        platforms,
        spikes,
        exit_rect,
        wife_pos,
        daughter_pos,
        level_width
    ) = load_level(path)

# РЕСТАРТ УРОВНЯ

def restart_level():

    start_level(current_level)

# СЛЕДУЮЩИЙ УРОВЕНЬ

def next_level():

    global current_level
    global game_state

    current_level += 1

    if current_level >= TOTAL_LEVELS:

        save_progress(0)

        game_state = STATE_VICTORY

        return

    save_progress(current_level)

    start_level(current_level)

# ПРОВЕРКА ШИПОВ

def check_spikes():

    for spike in spikes:

        if player.rect.colliderect(spike):

            restart_level()

            return
        
# ПРОВЕРКА ВЫХОДА

def check_exit():

    if player.rect.colliderect(exit_rect):

        next_level()

# КАМЕРА

def update_camera():

    camera.update(player,level_width,WIDTH)

# ЗАПУСК ПЕРВОГО УРОВНЯ

start_level(0)

# ОТРИСОВКА ПЛАТФОРМ

def draw_platforms():

    for platform in platforms:

        screen.blit(

            pygame.transform.scale(platform_img,(platform.width,platform.height)),(platform.x - camera.offset_x,platform.y))

# ОТРИСОВКА ШИПОВ

def draw_spikes():

    for spike in spikes:

        screen.blit(pygame.transform.scale(spikes_img,(spike.width,spike.height)),(spike.x - camera.offset_x,spike.y))

# ОТРИСОВКА ВЫХОДА

def draw_exit():

    screen.blit(

        pygame.transform.scale(exit_img,(exit_rect.width,exit_rect.height)),(exit_rect.x - camera.offset_x,exit_rect.y))

# ОТРИСОВКА ИГРОКА

def draw_player():

    screen.blit(

        pygame.transform.scale(slime_img,(player.rect.width,player.rect.height)),(player.rect.x - camera.offset_x,player.rect.y))

# ОТРИСОВКА ЖЕНЫ

def draw_wife():

    if wife_pos is None:
        return

    screen.blit(

        pygame.transform.scale(wife_img,(40,40)),(wife_pos[0] - camera.offset_x,wife_pos[1]))

# ОТРИСОВКА ДОЧЕРИ

def draw_daughter():

    if daughter_pos is None:
        return

    screen.blit(

        pygame.transform.scale(daughter_img,(30,30)),(daughter_pos[0] - camera.offset_x,daughter_pos[1]))

# ОТРИСОВКА УРОВНЯ

def draw_level():

    screen.blit(background_img,(0, 0))

    draw_platforms()

    draw_spikes()

    draw_exit()

    draw_player()

    draw_wife()

    draw_daughter()

# ТЕКСТ УРОВНЯ

def draw_level_text():

    text = small_font.render(f"Уровень {current_level + 1}",True,(255, 255, 255))

    screen.blit(text,(20, 20))

# ЭКРАН ПОБЕДЫ

def draw_victory():

    screen.blit(victory_bg,(0, 0))

    title = title_font.render("ПОБЕДА!",True,(255, 255, 255))

    screen.blit(title,(WIDTH // 2- title.get_width() // 2,100))

    text = font.render("Ты спас свою семью!",True,(255, 255, 255))

    screen.blit(text,(WIDTH // 2- text.get_width() // 2,250))

    screen.blit(pygame.transform.scale(wife_img,(70,70)),(WIDTH // 2 - 90,360))

    screen.blit(pygame.transform.scale(daughter_img,(55,55)),(WIDTH // 2 + 30,370))

    info = small_font.render("ENTER - новая игра",True,(255, 255, 255))

    screen.blit(info,(WIDTH // 2- info.get_width() // 2,520))

# ГЛАВНЫЙ ЦИКЛ

running = True

while running:

    clock.tick(FPS)

    # СОБЫТИЯ

    for event in pygame.event.get():

        if event.type == pygame.QUIT:

            running = False

        # МЕНЮ

        if game_state == STATE_MENU:
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = pygame.mouse.get_pos()
                if play_button.clicked(pos):
                    current_level = 0
                    save_progress(0)
                    start_level(0)
                    game_state = STATE_GAME

                elif continue_button.clicked(pos):
                    current_level = load_progress()

                    if current_level >= TOTAL_LEVELS:
                        current_level = 0
                    start_level(current_level)
                    game_state = STATE_GAME

                elif quit_button.clicked(pos):
                    running = False

        # ИГРА

        elif game_state == STATE_GAME:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    paused = not paused
                    
                if not paused:
                    
                    if event.key == pygame.K_SPACE:
                        player.jump()

            # ПАУЗА

            if paused:
                if event.type == pygame.MOUSEBUTTONDOWN:
                    pos = pygame.mouse.get_pos()

                    if pause_continue.clicked(pos):
                        paused = False

                    elif pause_restart.clicked(pos):
                        restart_level()
                        paused = False

                    elif pause_exit.clicked(pos):
                        paused = False
                        game_state = STATE_MENU

        # ПОБЕДА

        elif game_state == STATE_VICTORY:
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    save_progress(0)
                    current_level = 0
                    start_level(0)
                    game_state = STATE_MENU

    # ОБНОВЛЕНИЕ ИГРЫ

    if game_state == STATE_GAME:
        if not paused:
            player.update(platforms)
            update_camera()
            check_spikes()
            check_exit()

    # ОТРИСОВКА

    if game_state == STATE_MENU:

        screen.blit(menu_bg,(0, 0))

        title = title_font.render("The duty of Slime",True,(255, 255, 255))

        screen.blit(title,(WIDTH // 2- title.get_width() // 2,120))

        play_button.draw()

        continue_button.draw()

        quit_button.draw()

    # ИГРА

    elif game_state == STATE_GAME:

        draw_level()

        draw_level_text()

        if paused:

            overlay = pygame.Surface((WIDTH, HEIGHT))

            overlay.set_alpha(180)

            overlay.fill((0, 0, 0))

            screen.blit(overlay,(0, 0))

            title = title_font.render("ПАУЗА",True,(255, 255, 255))

            screen.blit(title,(WIDTH // 2- title.get_width() // 2,100))

            pause_continue.draw()

            pause_restart.draw()

            pause_exit.draw()

    # ПОБЕДА

    elif game_state == STATE_VICTORY:

        draw_victory()

    pygame.display.flip()

pygame.quit()

sys.exit()
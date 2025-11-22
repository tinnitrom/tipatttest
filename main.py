import pygame
from pygame import *
from random import randint
from tkinter import Tk, filedialog

class GameSprite(sprite.Sprite):
    def __init__(self, left=0, top=0, width=0, height=0):
        super().__init__()
        self.rect = self.image.get_rect()
        self.left = left
        self.top = top
        self.width = width
        self.height = height
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))


class MusicalInstrument(sprite.Sprite):
    def __init__(self, key, music, x, y, width, height, color):
        super().__init__()
        self.rect = Rect(x, y, width, height)
        self.color = color
        self.music = mixer.Sound(music)
        self.key = key

    def draw(self, surface):
        draw.ellipse(surface, self.color, self.rect)

    def play_music(self):
        self.music.play()

    def play_sound_on_click(self, x, y):
        if self.rect.collidepoint(x, y):
            self.play_music()

    def play_sond_on_pressed_key(self):
        key_pressed = key.get_pressed()
        if key_pressed[self.key]:
            self.play_music()


class Button:
    def __init__(self, x, y, width, height, color, text):
        self.rect = Rect(x, y, width, height)
        self.color = color
        self.text = text

    def draw(self, surface, font):
        # Отрисовка белой кнопки
        draw.rect(surface, (255, 255, 255), self.rect)
        # Отрисовка чёрной обводки
        draw.rect(surface, (0, 0, 0), self.rect, 3)
        # Отображение текста на кнопке
        text_surface = font.render(self.text, True, (0, 0, 0))  # Текст будет чёрным
        surface.blit(text_surface, (self.rect.x + 5, self.rect.y + 5))

    def is_clicked(self, pos):
        return self.rect.collidepoint(pos)


def open_file_dialog():
    root = Tk()
    root.withdraw()  # Скрыть основное окно tkinter
    file_path = filedialog.askopenfilename(filetypes=[("Music Files", "*.mp3;*.wav")])
    root.destroy()  # Закрыть окно tkinter
    return file_path


mixer.init()
font.init()

# Настройка окна
font = font.Font(None, 24)
font = pygame.font.SysFont('Arial', 24)

clock = time.Clock()

win_width = 700
win_height = 525

window = display.set_mode((win_width, win_height))
window.fill((13, 34, 100))
display.set_caption("SDmusic")

background = transform.scale(image.load("background2.jpeg"), (win_width, win_height))

# Музыкальные инструменты (как в изначальном коде)
tarelka1 = MusicalInstrument(K_q, "tarelka1.mp3", 20, 90, 140, 70, (100, 234, 89))
tarelka2 = MusicalInstrument(K_w, "tarelka2.mp3", 150, 50, 90, 60, (100, 234, 89))
tarelka3 = MusicalInstrument(K_e, "tarelka3.mp3", 240, 10, 150, 100, (100, 234, 89))
tarelka4 = MusicalInstrument(K_r, "tarelka4.mp3", 400, 30, 125, 70, (100, 234, 89))
tarelka5 = MusicalInstrument(K_t, "tarelka5.mp3", 425, 100, 140, 80, (100, 234, 89))
tarelka6 = MusicalInstrument(K_t, "tarelka6.mp3", 550, 150, 140, 80, (100, 234, 89))
tarelka7 = MusicalInstrument(K_y, "tarelka7.mp3", 120, 160, 130, 70, (100, 234, 89))

baraban1 = MusicalInstrument(K_a, "baraban1.mp3", 130, 130, 100, 40, (100, 234, 89))
baraban2 = MusicalInstrument(K_s, "baraban2.mp3", 230, 100, 90, 60, (100, 234, 89))
baraban3 = MusicalInstrument(K_d, "baraban3.mp3", 330, 100, 90, 60, (100, 234, 89))
baraban4 = MusicalInstrument(K_f, "baraban4.mp3", 40, 260, 140, 80, (100, 234, 89))
baraban5 = MusicalInstrument(K_g, "baraban5.mp3", 280, 190, 100, 70, (100, 234, 89))
baraban6 = MusicalInstrument(K_h, "baraban6.mp3", 450, 190, 110, 70, (100, 234, 89))
baraban7 = MusicalInstrument(K_j, "baraban7.mp3", 510, 240, 150, 100, (100, 234, 89))
baraban8 = MusicalInstrument(K_k, "baraban8.mp3", 160, 225, 160, 120, (100, 234, 89))
baraban9 = MusicalInstrument(K_k, "baraban9.mp3", 340, 225, 150, 110, (100, 234, 89))

group_music_ins = sprite.Group()
group_music_ins.add(tarelka1)
group_music_ins.add(tarelka2)
group_music_ins.add(tarelka3)
group_music_ins.add(tarelka4)
group_music_ins.add(tarelka5)
group_music_ins.add(tarelka6)
group_music_ins.add(tarelka7)

group_music_ins.add(baraban1)
group_music_ins.add(baraban2)
group_music_ins.add(baraban3)
group_music_ins.add(baraban4)
group_music_ins.add(baraban5)
group_music_ins.add(baraban6)
group_music_ins.add(baraban7)
group_music_ins.add(baraban8)
group_music_ins.add(baraban9)

# Кнопки управления
button_choose_music = Button(650, 10, 60, 40, (0, 128, 0), "♫")
button_stop_music = Button(580, 10, 60, 40, (255, 0, 0), "■")
button_play_music = Button(510, 10, 60, 40, (0, 255, 0), ">")

current_music = None

finish = False
game = True
music_paused = False

while game:
    for e in event.get():
        if e.type == QUIT:
            quit()
        if e.type == MOUSEBUTTONDOWN and e.button == 1:
            x, y = e.pos
            # Проверяем нажатие на кнопки
            if button_choose_music.is_clicked((x, y)):
                music_path = open_file_dialog()
                if music_path:
                    if current_music:
                        mixer.music.stop()
                    mixer.music.load(music_path)
                    mixer.music.play(-1)  # Зацикливаем
                    current_music = music_path
            elif button_stop_music.is_clicked((x, y)):
                if current_music:
                    mixer.music.pause()
                    music_paused = True
            elif button_play_music.is_clicked((x, y)):
                if current_music and music_paused:
                    mixer.music.unpause()
                    music_paused = False

            # Проверка нажатия на музыкальные инструменты
            for music_ins in group_music_ins:
                music_ins.play_sound_on_click(x, y)
        elif e.type == KEYDOWN:
            for music_ins in group_music_ins:
                music_ins.play_sond_on_pressed_key()

    window.blit(background, (0, 0))

    # Отрисовка кнопок
    button_choose_music.draw(window, font)
    button_stop_music.draw(window, font)
    button_play_music.draw(window, font)

    display.update()
    clock.tick(50)
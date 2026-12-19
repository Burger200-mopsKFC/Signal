# Pygame рисует сцену и ждёт, пока игрок выберет ответ.
import os
import pygame

# Ищем картинки рядом с этим файлом, даже при запуске из другой папки.
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# Включаем графику и звук. Размер окна задаём в пикселях.
pygame.init()
window = pygame.display.set_mode((960, 570))
pygame.display.set_caption("Сигнал из будущего")
font = pygame.font.SysFont("arial,dejavusans", 23)
bold = pygame.font.SysFont("arial,dejavusans", 22, bold=True)
clock = pygame.time.Clock()


def picture(file, width, height):
    # Приводим любой рисунок к размеру, отведённому ему на экране.
    image = pygame.image.load("images/" + file)
    return pygame.transform.scale(image, (width, height))


def say(text):
    # Переносим слова, если строка стала слишком длинной.
    line = ""
    y = 385
    for word in text.split():
        if font.size(line + word)[0] > 880:
            window.blit(font.render(line, True, "white"), (36, y))
            line = ""
            y += 29
        line += word + " "
    window.blit(font.render(line, True, "white"), (36, y))


def scene(background, hero, sound, name, text, buttons, hero2=""):
    # Рисуем слоями. Сначала фон, поверх него герои, ниже — диалог.
    # Координаты отсчитываем от левого верхнего угла вправо и вниз.
    window.fill("#131731")
    window.blit(picture(background, 960, 330), (0, 0))
    window.blit(picture(hero, 208, 195), (170, 127))
    # Второй герой появляется справа, если для него передан файл.
    if hero2:
        window.blit(picture(hero2, 208, 195), (582, 127))
    window.blit(bold.render(name, True, "#ffcf83"), (36, 350))
    window.blit(font.render("F5  ·  Обновить игру", True, "#ccfff3"), (690, 350))
    say(text)

    # Если на компьютере нет звука, можно играть без него.
    if pygame.mixer.get_init():
        try:
            pygame.mixer.stop()
            if sound:
                pygame.mixer.Sound("sounds/" + sound).play()
        except (FileNotFoundError, pygame.error):
            print("Проверь звук", sound)

    # Делим нижнюю строку поровну между кнопками.
    width = 900 // len(buttons)
    boxes = []
    for i in range(len(buttons)):
        box = pygame.Rect(36 + i * width, 484, width - 12, 60)
        boxes.append(box)

    # Пока игрок думает, подсвечиваем кнопку под мышкой.
    while True:
        for i in range(len(buttons)):
            box = boxes[i]
            color = "#86efdc" if box.collidepoint(pygame.mouse.get_pos()) else "#ccfff3"
            pygame.draw.rect(window, color, box, border_radius=12)
            label = bold.render(buttons[i], True, "#131731")
            window.blit(label, label.get_rect(center=box.center))
        pygame.display.flip()

        for event in pygame.event.get():
            # F5 передаёт управление обратно в play.py для перезагрузки.
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F5:
                raise InterruptedError
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                for i in range(len(boxes)):
                    if boxes[i].collidepoint(event.pos):
                        # Python считает с нуля, а игрок — с единицы.
                        return i + 1
        # Достаточно проверять мышку 30 раз в секунду.
        clock.tick(30)

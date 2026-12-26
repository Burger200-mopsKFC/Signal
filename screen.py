# Pygame рисует сцену и ждёт, пока игрок выберет ответ.
import math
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


# --- Анимация казни Терутеру -------------------------------------------------
# Рисуем её на маленьком холсте 320 × 190 и растягиваем втрое.
# Так сохраняется крупная пиксельная манера игры.
INK = "#191831"
CREAM = "#FFF2CC"
ORANGE = "#FF9050"
TEAL = "#49DCD9"
SILVER = "#B8C4D6"
GOLD = "#FFD34D"

# Моменты этапов казни в секундах от начала анимации.
T_ARRIVE = 2.4
T_FLOUR_DROP = 2.6
T_FLOUR_HIT = 3.4
T_FLOUR_SHOW = 4.5
T_OIL_DROP = 5.9
T_OIL_HIT = 6.7
T_OIL_SHOW = 7.8
T_CHAIN_START = 9.2
T_CHAIN_ATTACH = 10.0
T_LIFT_START = 10.8
T_LIFT_END = 12.0
T_FLIGHT_END = 15.8
T_DROP = 16.2
T_SPLASH = 16.9
T_CRISPY = 19.6
T_END = 22.2

# Высота, на которой Терутеру стоит на песке, и высота щиколоток.
STAND_TOP = 116
STAND_ANKLE = 154
HANG = 32


def rnd(i, salt=0):
    # Одна и та же «случайная» дробь от 0 до 1 — чтобы частицы не дёргались.
    return (math.sin(i * 12.9898 + salt * 78.233) * 43758.5453) % 1.0


def clamp(value, low=0.0, high=1.0):
    if value < low:
        return low
    if value > high:
        return high
    return value


def ease(value):
    # Плавное начало и плавный конец движения.
    value = clamp(value)
    return value * value * (3 - 2 * value)


def painted_spots(sprite, spots, color):
    # Кладём пятнышки только туда, где у спрайта есть непрозрачные пиксели.
    for x, y in spots:
        if sprite.get_at((x, y)).a > 0:
            pygame.draw.rect(sprite, color, (x - 1, y - 1, 4, 4))


def make_flour_sprite(sprite):
    copy = sprite.copy()
    tint = pygame.Surface(sprite.get_size(), pygame.SRCALPHA)
    tint.fill((120, 114, 102, 255))
    copy.blit(tint, (0, 0), special_flags=pygame.BLEND_RGB_ADD)
    spots = [(14, 4), (26, 3), (18, 12), (30, 16), (12, 21), (24, 20),
             (34, 24), (16, 28), (28, 30), (20, 33), (36, 32), (18, 40),
             (30, 41), (24, 38)]
    painted_spots(copy, spots, (255, 250, 235))
    return copy


def make_oil_sprite(sprite):
    copy = sprite.copy()
    copy.fill((255, 200, 105), special_flags=pygame.BLEND_RGB_MULT)
    spots = [(14, 12), (28, 18), (20, 28), (32, 30), (16, 38), (26, 40)]
    painted_spots(copy, spots, (255, 240, 170))
    return copy


def make_crispy_sprite(sprite):
    # Золотистая корочка с крошками панировки.
    copy = sprite.copy()
    copy.fill((255, 178, 92), special_flags=pygame.BLEND_RGB_MULT)
    seed = 17
    colors = [(255, 224, 150), (214, 140, 64), (146, 78, 36), (255, 242, 204)]
    for i in range(180):
        seed = (seed * 1103515245 + 12345) % 2147483648
        x = (seed // 65536) % 64
        seed = (seed * 1103515245 + 12345) % 2147483648
        y = (seed // 65536) % 60
        x -= x % 4
        y -= y % 4
        if 4 <= x <= 56 and 4 <= y <= 52 and copy.get_at((x, y)).a > 0:
            pygame.draw.rect(copy, colors[i % 4], (x, y, 4, 4))
    return copy


def make_execution_art():
    # Загружаем спрайты один раз перед показом казни.
    art = {}
    art["beach"] = pygame.image.load("images/beach.png").convert()
    teru = pygame.image.load("images/teruteru.png").convert_alpha()
    art["teru"] = pygame.transform.smoothscale(teru, (48, 45))
    art["flour"] = make_flour_sprite(art["teru"])
    art["oil"] = make_oil_sprite(art["teru"])
    art["crispy"] = make_crispy_sprite(pygame.transform.smoothscale(teru, (64, 60)))
    mono = pygame.image.load("images/monokuma.png").convert_alpha()
    art["mono"] = pygame.transform.smoothscale(mono, (32, 30))
    return art


def draw_beach_scene(canvas, art):
    # Исходный пляж занимает 320 × 110, ниже продолжаем песок.
    canvas.blit(art["beach"], (0, 0))
    pygame.draw.rect(canvas, (255, 231, 176), (0, 110, 320, 80))
    for x, y in ((22, 128), (70, 152), (112, 140), (205, 163), (268, 146),
                 (300, 174), (48, 176), (188, 180)):
        pygame.draw.rect(canvas, (255, 176, 96), (x, y, 4, 2))


def draw_volcano_scene(canvas, t):
    # Небо полосами: от тёмно-синего к закатному оранжевому у горизонта.
    pygame.draw.rect(canvas, (28, 38, 92), (0, 0, 320, 40))
    pygame.draw.rect(canvas, (44, 70, 146), (0, 40, 320, 36))
    pygame.draw.rect(canvas, (82, 126, 192), (0, 76, 320, 28))
    pygame.draw.rect(canvas, (236, 138, 92), (0, 104, 320, 14))
    # Облака медленно плывут по небу.
    for i in range(3):
        cx = int((i * 130 + 40 + t * (4 + i)) % 360) - 24
        cy = 24 + i * 17
        pygame.draw.rect(canvas, (255, 224, 196), (cx, cy, 44, 8), border_radius=4)
        pygame.draw.rect(canvas, (255, 242, 232), (cx + 8, cy - 4, 24, 8), border_radius=4)
    # Море до самого низа, остров с вулканом закроет центр.
    pygame.draw.rect(canvas, (28, 105, 144), (0, 118, 320, 72))
    for y in (126, 140, 154, 168, 180):
        pygame.draw.rect(canvas, (53, 164, 188), (0, y, 320, 2))
    for x, y in ((18, 132), (56, 148), (272, 136), (292, 158), (30, 174), (280, 176)):
        pygame.draw.rect(canvas, (180, 240, 240), (x, y, 14, 2))
    # Гора-вулкан.
    mountain = [(0, 190), (36, 172), (84, 154), (118, 134), (140, 121),
                (152, 114), (160, 112), (168, 114), (180, 121), (202, 134),
                (236, 154), (286, 172), (320, 190)]
    pygame.draw.polygon(canvas, (62, 46, 66), mountain)
    pygame.draw.lines(canvas, INK, False, mountain[:7], 2)
    pygame.draw.lines(canvas, INK, False, mountain[6:], 2)
    # Светлые гребни и потёки лавы по склонам.
    pygame.draw.lines(canvas, (104, 70, 78), False, [(146, 124), (112, 146), (74, 164), (34, 180)], 2)
    pygame.draw.lines(canvas, (104, 70, 78), False, [(176, 124), (208, 146), (248, 164), (296, 180)], 2)
    stream = [(170, 124), (190, 136), (206, 152), (228, 163), (234, 170),
              (216, 164), (194, 148), (174, 134)]
    pygame.draw.polygon(canvas, ORANGE, stream)
    pygame.draw.lines(canvas, GOLD, False, [(174, 128), (192, 140), (210, 155), (228, 165)], 2)
    pygame.draw.polygon(canvas, ORANGE, [(146, 128), (130, 140), (114, 152), (100, 158),
                                         (118, 146), (140, 136)])
    # Жерло: тёмная чаша и кипящая лава.
    pygame.draw.ellipse(canvas, INK, (134, 112, 52, 16))
    pygame.draw.ellipse(canvas, (40, 26, 44), (136, 114, 48, 13))
    pulse = 1 if int(t * 4) % 2 == 0 else 0
    pygame.draw.ellipse(canvas, ORANGE, (141, 116, 38, 9))
    pygame.draw.ellipse(canvas, GOLD, (148, 118 + pulse, 24, 5))
    # Свечение над кратером.
    glow = pygame.Surface((320, 190), pygame.SRCALPHA)
    pygame.draw.circle(glow, (255, 150, 70, 36 + pulse * 12), (160, 120), 28)
    canvas.blit(glow, (0, 0))
    # Столб дыма и искры поднимаются вверх.
    smoke = pygame.Surface((320, 190), pygame.SRCALPHA)
    for i in range(9):
        p = (t * 0.10 + i / 9.0) % 1.0
        sx = 160 + math.sin(p * 5 + i) * 9 + p * 26
        sy = 112 - p * 86
        r = int(5 + p * 14)
        a = int(150 * (1 - p) + 20)
        pygame.draw.circle(smoke, (64, 56, 86, a), (int(sx), int(sy)), r)
    for i in range(10):
        p = (t * 0.45 + rnd(i, 31)) % 1.0
        ex = int(160 - 16 + 32 * rnd(i, 32) + 8 * math.sin(t * 3 + i))
        ey = int(116 - p * 66)
        a = int(255 * (1 - p))
        if a > 20:
            pygame.draw.rect(smoke, (255, 190, 80, a), (ex, ey, 2, 2))
    canvas.blit(smoke, (0, 0))


def draw_helicopter(canvas, x, y, t, art):
    # Хвостовая балка и киль.
    pygame.draw.polygon(canvas, INK, [(x + 24, y - 9), (x + 74, y - 13),
                                      (x + 74, y - 5), (x + 24, y + 2)])
    pygame.draw.polygon(canvas, (58, 56, 90), [(x + 27, y - 7), (x + 72, y - 11),
                                               (x + 72, y - 5), (x + 27, y)])
    pygame.draw.polygon(canvas, INK, [(x + 66, y - 20), (x + 78, y - 18),
                                      (x + 78, y - 2), (x + 66, y - 6)])
    pygame.draw.polygon(canvas, TEAL, [(x + 69, y - 15), (x + 76, y - 14),
                                       (x + 76, y - 6), (x + 69, y - 8)])
    # Хвостовой винт вращается.
    spin = int(10 * math.sin(t * 40))
    pygame.draw.line(canvas, INK, (x + 80, y - 16), (x + 80, y - 16 + spin), 2)
    pygame.draw.line(canvas, CREAM, (x + 80, y - 17), (x + 80, y - 17 + spin), 1)
    # Корпус и цветные полосы.
    pygame.draw.rect(canvas, INK, (x - 46, y - 16, 78, 32), border_radius=12)
    pygame.draw.rect(canvas, (52, 51, 82), (x - 44, y - 14, 74, 28), border_radius=10)
    pygame.draw.rect(canvas, TEAL, (x - 42, y + 5, 60, 5))
    pygame.draw.rect(canvas, ORANGE, (x - 42, y + 10, 34, 3))
    # Кабина со стеклом слева.
    pygame.draw.polygon(canvas, INK, [(x - 43, y - 12), (x - 16, y - 14),
                                      (x - 10, y + 6), (x - 40, y + 4)])
    pygame.draw.polygon(canvas, (143, 231, 255), [(x - 40, y - 10), (x - 19, y - 12),
                                                  (x - 14, y + 4), (x - 38, y + 2)])
    pygame.draw.line(canvas, (225, 250, 255), (x - 35, y - 8), (x - 32, y), 2)
    # Шасси и бомболюк снизу.
    pygame.draw.line(canvas, INK, (x - 26, y + 16), (x - 26, y + 20), 2)
    pygame.draw.line(canvas, INK, (x + 4, y + 16), (x + 4, y + 20), 2)
    pygame.draw.rect(canvas, INK, (x - 32, y + 19, 44, 3), border_radius=1)
    pygame.draw.rect(canvas, INK, (x - 18, y + 14, 20, 5), border_radius=2)
    pygame.draw.rect(canvas, ORANGE, (x - 14, y + 15, 12, 2))
    # Несущий винт: мачта и размытые лопасти.
    pygame.draw.rect(canvas, INK, (x - 6, y - 22, 4, 10))
    blade = int(7 * math.sin(t * 45))
    pygame.draw.line(canvas, INK, (x - 34 - blade, y - 23), (x + 34 + blade, y - 23), 3)
    pygame.draw.line(canvas, CREAM, (x - 28 - blade, y - 23), (x + 28 + blade, y - 23), 1)
    # Монокума выглядывает из люка сверху.
    canvas.blit(art["mono"], (x - 36, y - 41 + int(0.8 * math.sin(t * 6))))


def draw_chain(canvas, x1, y1, x2, y2):
    # Цепь из чередующихся звеньев между двумя точками.
    dist = math.hypot(x2 - x1, y2 - y1)
    links = max(1, int(dist // 6))
    for i in range(links + 1):
        p = i / links
        cx = int(x1 + (x2 - x1) * p)
        cy = int(y1 + (y2 - y1) * p)
        if i % 2 == 0:
            pygame.draw.rect(canvas, INK, (cx - 4, cy - 3, 8, 6), border_radius=2)
            pygame.draw.rect(canvas, SILVER, (cx - 3, cy - 2, 6, 4), border_radius=1)
        else:
            pygame.draw.rect(canvas, INK, (cx - 2, cy - 4, 4, 8), border_radius=2)
            pygame.draw.rect(canvas, CREAM, (cx - 1, cy - 3, 2, 6), border_radius=1)


def draw_bomb(canvas, x, y, kind):
    x = int(x)
    y = int(y)
    pygame.draw.circle(canvas, INK, (x, y), 8)
    pygame.draw.circle(canvas, (64, 62, 96), (x, y), 6)
    pygame.draw.circle(canvas, CREAM, (x - 2, y - 2), 2)
    # Запал с искрой.
    pygame.draw.rect(canvas, INK, (x - 1, y - 13, 2, 6))
    spark = CREAM if kind == "flour" else GOLD
    pygame.draw.circle(canvas, spark, (x + 1, y - 14), 2)
    # Цветная метка подсказывает начинку.
    if kind == "flour":
        pygame.draw.rect(canvas, CREAM, (x - 5, y - 1, 10, 3))
    else:
        pygame.draw.rect(canvas, GOLD, (x - 5, y - 1, 10, 3))


def draw_teru(canvas, sprite, cx, top, angle=0):
    # angle — небольшой наклон вокруг центра спрайта.
    if abs(angle) > 0.5:
        rotated = pygame.transform.rotate(sprite, angle)
        rect = rotated.get_rect(center=(int(cx), int(top + sprite.get_height() / 2)))
        canvas.blit(rotated, rect)
    else:
        canvas.blit(sprite, (int(cx - sprite.get_width() / 2), int(top)))


def draw_flour_explosion(canvas, x, y, p):
    # Белое облако муки и разлетающиеся комочки.
    surf = pygame.Surface((320, 190), pygame.SRCALPHA)
    grow = min(1.0, p / 0.25)
    fade = max(0.0, 1.0 - max(0.0, p - 0.45) / 0.55)
    puffs = ((-20, 2, 15), (18, 0, 17), (-4, -14, 19), (26, -10, 10),
             (-28, -10, 11), (2, 8, 16))
    for i, (dx, dy, r) in enumerate(puffs):
        rr = int(r * (0.6 + 0.5 * grow) * (0.8 + 0.2 * math.sin(p * 10 + i)))
        if rr > 0:
            pygame.draw.circle(surf, (255, 250, 235, int(235 * fade)), (x + dx, y + dy), rr)
    for i in range(26):
        ang = rnd(i, 1) * math.tau
        dist = (10 + 70 * p) * (0.35 + 0.65 * rnd(i, 2))
        px = int(x + math.cos(ang) * dist)
        py = int(y + math.sin(ang) * dist * 0.75 - 10 * p)
        size = 2 + int(rnd(i, 3) * 2)
        alpha = int(255 * max(0.0, 1.0 - p))
        if alpha > 0:
            pygame.draw.rect(surf, (255, 248, 228, alpha), (px, py, size, size))
    canvas.blit(surf, (0, 0))


def draw_oil_explosion(canvas, x, y, p):
    # Золотистое облако масла и брызги дугами.
    surf = pygame.Surface((320, 190), pygame.SRCALPHA)
    grow = min(1.0, p / 0.3)
    fade = max(0.0, 1.0 - max(0.0, p - 0.5) / 0.5)
    for dx, dy, r in ((-10, 4, 22), (12, 4, 20), (0, -6, 24)):
        rr = int(r * (0.5 + 0.7 * grow))
        if rr > 0:
            pygame.draw.circle(surf, (255, 190, 60, int(180 * fade)), (x + dx, y + dy), rr)
    for i in range(34):
        ang = -math.pi * (0.15 + 0.7 * rnd(i, 4))
        speed = 30 + 55 * rnd(i, 5)
        px = int(x + math.cos(ang) * speed * p * 1.6)
        py = int(y + math.sin(ang) * speed * p * 1.6 + 46 * p * p)
        r = 2 + int(rnd(i, 6) * 2)
        alpha = int(240 * fade)
        if alpha > 10:
            pygame.draw.circle(surf, (255, 200, 60, alpha), (px, py), r + 1)
            pygame.draw.circle(surf, (255, 240, 160, alpha), (px, py), max(1, r - 1))
    canvas.blit(surf, (0, 0))


def draw_lava_eruption(canvas, q):
    # q — секунд после падения в вулкан.
    surf = pygame.Surface((320, 190), pygame.SRCALPHA)
    x, y = 160, 118
    if q < 0.5:
        alpha = int(200 * (1 - q / 0.5))
        pygame.draw.rect(surf, (255, 200, 90, alpha), (0, 0, 320, 190))
    for i in range(38):
        ang = -math.pi * (0.1 + 0.8 * rnd(i, 7))
        speed = 45 + 80 * rnd(i, 8)
        life = 0.85 + 0.6 * rnd(i, 9)
        if q < life:
            p = q / life
            px = x + math.cos(ang) * speed * p * 1.2
            py = y + math.sin(ang) * speed * p * 1.5 + 72 * p * p
            r = 2 + int(3 * (1 - p) * rnd(i, 10))
            color = ORANGE if i % 2 else GOLD
            pygame.draw.circle(surf, color, (int(px), int(py)), r)
            if i % 4 == 0:
                pygame.draw.circle(surf, CREAM, (int(px), int(py)), 1)
    if q > 0.5:
        # Пузыри и волны кипящей лавы в жерле.
        for i in range(12):
            p = (q * (0.6 + rnd(i, 11)) + rnd(i, 12)) % 1.0
            bx = x - 18 + int(36 * rnd(i, 13)) + int(4 * math.sin(q * 4 + i))
            by = y + int(10 - 24 * p)
            r = max(1, int(4 * (1 - p)))
            pygame.draw.circle(surf, (255, 211, 77, 230), (bx, by), r)
    canvas.blit(surf, (0, 0))


def draw_crispy_finale(canvas, t, art):
    # Терутеру поднимается из жерла уже в золотистой панировке.
    p = ease((t - T_CRISPY) / 0.9)
    top = int(108 - 18 * p)
    cx = 160
    q = t - T_CRISPY
    glow = pygame.Surface((320, 190), pygame.SRCALPHA)
    pygame.draw.ellipse(glow, (255, 160, 70, 70 + int(20 * math.sin(q * 5))), (104, top - 8, 112, 76))
    canvas.blit(glow, (0, 0))
    canvas.blit(art["crispy"], (cx - 32, top))
    # Пар и сверкающие искорки.
    surf = pygame.Surface((320, 190), pygame.SRCALPHA)
    for i in range(5):
        phase = (q * 0.5 + i / 5.0) % 1.0
        sx = cx - 24 + i * 12 + int(4 * math.sin(q * 3 + i))
        sy = top - 4 - int(phase * 28)
        alpha = int(200 * (1 - phase))
        if alpha > 10:
            pygame.draw.ellipse(surf, (255, 250, 235, alpha), (sx, sy, 3, 8))
    for i in range(8):
        phase = (q * 0.9 + i * 0.37) % 1.0
        sx = cx - 38 + int(76 * rnd(i, 41))
        sy = top - 6 + int(70 * rnd(i, 42))
        size = 2 + int(2 * math.sin(phase * math.pi))
        alpha = int(255 * math.sin(phase * math.pi))
        if alpha > 20:
            pygame.draw.line(surf, (255, 242, 204, alpha), (sx - size * 2, sy), (sx + size * 2, sy), 1)
            pygame.draw.line(surf, (255, 242, 204, alpha), (sx, sy - size * 2), (sx, sy + size * 2), 1)
    # Золотые крошки осыпаются вниз.
    for i in range(10):
        phase = (q * 0.55 + rnd(i, 43)) % 1.0
        kx = cx - 34 + int(68 * rnd(i, 44))
        ky = top + 10 + int(56 * phase)
        alpha = int(255 * (1 - phase))
        pygame.draw.rect(surf, (255, 220, 140, alpha), (kx, ky, 3, 3))
    canvas.blit(surf, (0, 0))


def caption_for(t):
    if t < T_ARRIVE:
        return "Казнь Терутеру начинается... Над пляжем появляется вертолёт Монокумы!"
    if t < T_OIL_DROP:
        return "Первая бомба — мука! Теперь Терутеру весь в муке."
    if t < T_CHAIN_START:
        return "Вторая бомба — масло! Теперь он весь блестит от масла."
    if t < T_LIFT_END:
        return "Цепь цепляется за ноги — вертолёт поднимает Терутеру в воздух."
    if t < T_DROP:
        return "Вертолёт несёт его к вулкану..."
    if t < T_CRISPY:
        return "Вертолёт отпускает цепь — Терутеру падает прямо в жерло вулкана!"
    return "…и он становится хрустящим, в золотистой панировке — как жареная курочка!"


def draw_execution_frame(canvas, t, art):
    # Рисуем один кадр анимации для момента t.
    canvas.fill(INK)
    # Фон: пляж, плавный переход в вулкан, затем только вулкан.
    fade_end = T_FLIGHT_END - 0.6
    if t < T_LIFT_END:
        draw_beach_scene(canvas, art)
    elif t < fade_end:
        draw_beach_scene(canvas, art)
        p = clamp((t - T_LIFT_END) / (fade_end - T_LIFT_END))
        volcano = pygame.Surface((320, 190))
        draw_volcano_scene(volcano, t)
        volcano.set_alpha(int(255 * p))
        canvas.blit(volcano, (0, 0))
    else:
        draw_volcano_scene(canvas, t)

    # Где сейчас вертолёт.
    if t < T_LIFT_START:
        arrive = ease(t / 2.2)
        hx = 360 + (232 - 360) * arrive
        hy = 42 + 1.5 * math.sin(t * 3.0)
    elif t < T_LIFT_END:
        p = ease((t - T_LIFT_START) / (T_LIFT_END - T_LIFT_START))
        hx = 232 + (210 - 232) * p
        hy = 42 + 1.0 * math.sin(t * 3.0)
    elif t < T_FLIGHT_END:
        p = ease((t - T_LIFT_END) / (T_FLIGHT_END - T_LIFT_END))
        hx = 210 + (160 - 210) * p
        hy = 42 + 1.5 * math.sin(t * 2.4)
    else:
        hx = 160
        hy = 42 + 1.2 * math.sin((t - T_FLIGHT_END) * 2.5)
    hx = int(hx)
    hy = int(hy)
    chain_start = (hx - 8, hy + 14)

    # Спрайт Терутеру зависит от того, во что он уже вымазан.
    teru_sprite = art["teru"]
    if t >= T_FLOUR_SHOW:
        teru_sprite = art["flour"]
    if t >= T_OIL_SHOW:
        teru_sprite = art["oil"]

    # Сначала герой и цепь, затем взрывы поверх них.
    if t < T_CHAIN_START:
        hidden = (T_FLOUR_HIT <= t < T_FLOUR_SHOW) or (T_OIL_HIT <= t < T_OIL_SHOW)
        if not hidden:
            top = STAND_TOP + int(round(0.8 * math.sin(t * 2.5)))
            draw_teru(canvas, teru_sprite, 160, top)
    elif t < T_LIFT_START:
        top = STAND_TOP + int(round(0.8 * math.sin(t * 2.5)))
        draw_teru(canvas, teru_sprite, 160, top)
        p = clamp((t - T_CHAIN_START) / (T_CHAIN_ATTACH - T_CHAIN_START))
        end_x = chain_start[0] + (160 - chain_start[0]) * p
        end_y = chain_start[1] + (STAND_ANKLE - chain_start[1]) * p
        draw_chain(canvas, chain_start[0], chain_start[1], end_x, end_y)
        if p >= 1.0:
            # Цепь обвивает ноги.
            pygame.draw.rect(canvas, INK, (146, 149, 28, 8), border_radius=3)
            pygame.draw.rect(canvas, SILVER, (148, 151, 24, 4), border_radius=2)
            pygame.draw.rect(canvas, INK, (146, 155, 28, 7), border_radius=3)
            pygame.draw.rect(canvas, CREAM, (148, 157, 24, 3), border_radius=1)
    elif t < T_LIFT_END:
        p = ease((t - T_LIFT_START) / (T_LIFT_END - T_LIFT_START))
        cx = 160 + ((hx - 10) - 160) * p
        ankle_y = STAND_ANKLE + ((hy + HANG + 38) - STAND_ANKLE) * p
        top = ankle_y - 38
        draw_teru(canvas, teru_sprite, cx, top, angle=6 * math.sin(t * 4) * p)
        draw_chain(canvas, chain_start[0], chain_start[1], cx, ankle_y)
    elif t < T_DROP:
        cx = hx - 10
        ankle_y = hy + HANG + 38
        top = ankle_y - 38
        draw_teru(canvas, teru_sprite, cx, top, angle=7 * math.sin(t * 3.2))
        draw_chain(canvas, chain_start[0], chain_start[1], cx, ankle_y)
    elif t < T_SPLASH:
        # Свободное падение в жерло вулкана.
        p = (t - T_DROP) / (T_SPLASH - T_DROP)
        hy_drop = 42 + 1.2 * math.sin((T_DROP - T_FLIGHT_END) * 2.5)
        start_top = hy_drop + HANG
        top = start_top + (104 - start_top) * p * p
        draw_teru(canvas, teru_sprite, 160, top, angle=170 * p)
        swing = int(6 * math.sin((t - T_DROP) * 9))
        draw_chain(canvas, chain_start[0], chain_start[1],
                   chain_start[0] + swing, chain_start[1] + 26)

    # Бомбы летят из-под вертолёта.
    if T_FLOUR_DROP <= t < T_FLOUR_HIT:
        p = (t - T_FLOUR_DROP) / (T_FLOUR_HIT - T_FLOUR_DROP)
        draw_bomb(canvas, hx - 14 + (160 - (hx - 14)) * p, hy + 16 + (138 - (hy + 16)) * p * p, "flour")
    if T_OIL_DROP <= t < T_OIL_HIT:
        p = (t - T_OIL_DROP) / (T_OIL_HIT - T_OIL_DROP)
        draw_bomb(canvas, hx - 14 + (160 - (hx - 14)) * p, hy + 16 + (138 - (hy + 16)) * p * p, "oil")

    # Взрывы муки и масла.
    if T_FLOUR_HIT <= t < T_FLOUR_HIT + 1.7:
        draw_flour_explosion(canvas, 160, 138, (t - T_FLOUR_HIT) / 1.7)
    if T_OIL_HIT <= t < T_OIL_HIT + 1.6:
        draw_oil_explosion(canvas, 160, 138, (t - T_OIL_HIT) / 1.6)

    # Вертолёт поверх фона и цепи.
    draw_helicopter(canvas, hx, hy, t, art)

    # Вулкан: фонтан лавы, а затем готовый Терутеру в панировке.
    if t >= T_SPLASH:
        draw_lava_eruption(canvas, t - T_SPLASH)
    if t >= T_CRISPY:
        draw_crispy_finale(canvas, t, art)


def draw_caption(text):
    # Тёмная плашка внизу экрана с пояснением этапа казни.
    box = pygame.Surface((960, 68), pygame.SRCALPHA)
    box.fill((19, 23, 49, 215))
    window.blit(box, (0, 502))
    lines = []
    line = ""
    for word in text.split():
        probe = (line + " " + word).strip()
        if bold.size(probe)[0] > 900 and line:
            lines.append(line)
            line = word
        else:
            line = probe
    if line:
        lines.append(line)
    y = 514 if len(lines) == 1 else 508
    for part in lines[:2]:
        image = bold.render(part, True, CREAM)
        window.blit(image, image.get_rect(center=(480, y + 12)))
        y += 28


def execution():
    # Полноэкранная анимация казни после верного вердикта.
    pygame.event.clear()
    art = make_execution_art()
    canvas = pygame.Surface((320, 190))
    small = pygame.font.SysFont("arial,dejavusans", 16)
    start = pygame.time.get_ticks()
    cues = [(0.0, "call.wav"), (T_FLOUR_HIT, "echo.wav"), (T_OIL_HIT, "echo.wav"),
            (T_CHAIN_ATTACH, "echo.wav"), (T_DROP, "echo.wav"), (T_CRISPY, "song.wav")]
    played = set()
    while True:
        for event in pygame.event.get():
            if event.type == pygame.KEYDOWN and event.key == pygame.K_F5:
                raise InterruptedError
            if event.type == pygame.QUIT:
                pygame.quit()
                raise SystemExit
            if event.type == pygame.KEYDOWN and event.key in (pygame.K_SPACE, pygame.K_ESCAPE):
                return
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                return
        t = (pygame.time.get_ticks() - start) / 1000.0
        if t >= T_END:
            return
        if pygame.mixer.get_init():
            for i, (when, name) in enumerate(cues):
                if t >= when and i not in played:
                    played.add(i)
                    try:
                        pygame.mixer.stop()
                        pygame.mixer.Sound("sounds/" + name).play()
                    except (FileNotFoundError, pygame.error):
                        print("Проверь звук", name)
        draw_execution_frame(canvas, t, art)
        # Короткая тряска экрана при попаданиях.
        shake = 0
        for hit in (T_FLOUR_HIT, T_OIL_HIT, T_SPLASH):
            if 0 <= t - hit < 0.25:
                shake = max(shake, int(5 * (1 - (t - hit) / 0.25)))
        dx = int(math.sin(t * 90) * shake)
        dy = int(math.cos(t * 70) * shake)
        window.fill(INK)
        window.blit(pygame.transform.scale(canvas, (960, 570)), (dx, dy))
        draw_caption(caption_for(t))
        hint = small.render("Пробел или клик — пропустить", True, "#ccfff3")
        window.blit(hint, (960 - hint.get_width() - 16, 14))
        pygame.display.flip()
        clock.tick(60)

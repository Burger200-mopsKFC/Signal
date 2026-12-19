# Начни читать здесь. def описывает сцену, а запускаем мы её внизу файла.
# Из screen.py берём готовую функцию scene. Она показывает картинку,
# проигрывает звук и возвращает номер кнопки, которую нажал игрок.
# При прямом запуске из VS Code включаем поддержку F5.
if __name__ == "__main__":
    import play

from screen import scene


def start():
    # Хаджиме просыпается на пляже. Второго героя нет, поэтому сначала он один.
    # background — фон, hero — наш герой, оба файла лежат в images.
    return scene(
        background="beach.png", hero="hajime.png", sound="call.wav",
        name="Хаджиме",
        text="Н-н... Голова гудит. Песок? Море? Над головой кричат чайки... Где я?",
        buttons=["Осмотреться"]
    )


def nagito_asks():
    # Справа появляется Нагито и спрашивает о самочувствии.
    # Кнопки дают развилку: 1 — оттолкнуть, 2 — пообщаться.
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Нагито",
        text="Очнулся? Слава богу... Ты лежал без сознания. Как самочувствие? Не тошнит?",
        buttons=["Оттолкнуть", "Пообщаться"]
    )


# Первый финал: игрок оттолкнул Нагито.
def push():
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="echo.wav",
        name="Нагито",
        text="Ха-ха... Всё хорошо. Для обычного человека это не удивительная реакция. Я не в обиде.",
        buttons=["Начать заново"]
    )


# Второй путь: разговор о том, как они оказались на острове.
def talk_1():
    # Хаджиме — реалист, пытается вспомнить хоть что-то.
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Хаджиме",
        text="Погоди... Где мы? Я ведь шёл на вступительную церемонию в Академию Пик Надежды...",
        buttons=["Дальше"]
    )


def talk_2():
    # Нагито вежлив и спокоен, но тоже не помнит, как попал сюда.
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Нагито",
        text="И я не помню, как здесь оказался. Очнулся на песке и увидел тебя. Кажется, это остров Джебервок.",
        buttons=["Дальше"]
    )


def talk_3():
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Хаджиме",
        text="Остров? Но я помню только, как подходил к академии... а потом — темнота. Как мы тут оказались?",
        buttons=["Дальше"]
    )


def talk_4():
    # В начале игры Нагито предполагает, что это особое испытание Академии.
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Нагито",
        text="Не знаю. Я плыл на корабле к острову, а очнулся уже на берегу. Может, это особое испытание Академии?",
        buttons=["Дальше"]
    )


def talk_5():
    # Хаджиме скептически относится к странным объяснениям.
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Хаджиме",
        text="Испытание? Посреди пляжа и пальм? Слишком странно даже для Пик Надежды. И ты кто вообще?",
        buttons=["Дальше"]
    )


def talk_6():
    # Нагито представляет себя и говорит о таланте с самоиронией.
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Нагито",
        text="Ха-ха, прости. Я Нагито Комаэда, класс 77-Б. Я всего лишь Счастливчик — выиграл место в лотерею.",
        buttons=["Дальше"]
    )


def talk_7():
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="",
        name="Хаджиме",
        text="Счастливчик по лотерее? И ты правда думаешь, что нас привезли сюда ради испытания?",
        buttons=["Дальше"]
    )


def talk_8():
    # Нагито верит в удачу и надежду, как и в оригинальной игре.
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="call.wav",
        name="Нагито",
        text="Кто знает... Может, это и есть надежда. Или удача свела нас не просто так. Давай поищем остальных.",
        buttons=["Дальше"]
    )


def talk_9():
    return scene(
        background="beach.png", hero="hajime.png", hero2="nagito.png",
        sound="song.wav",
        name="Хаджиме",
        text="Ладно, Счастливчик. Пойдём осмотрим остров. Только без глупостей.",
        buttons=["Начать заново"]
    )


# Каждый круг — новое прохождение.
while True:
    start()
    choice = nagito_asks()
    # Если игрок оттолкнул Нагито — первый финал, иначе начинается разговор.
    if choice == 1:
        push()
    else:
        talk_1()
        talk_2()
        talk_3()
        talk_4()
        talk_5()
        talk_6()
        talk_7()
        talk_8()
        talk_9()

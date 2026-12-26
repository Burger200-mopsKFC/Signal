# Начни читать здесь. def описывает сцену, а запускаем мы её внизу файла.
# Из screen.py берём готовую функцию scene. Она показывает картинку,
# проигрывает звук и возвращает номер кнопки, которую нажал игрок.
# При прямом запуске из VS Code включаем поддержку F5.
if __name__ == "__main__":
    import play

from screen import scene, execution

# 16 человек из класса 77-Б. Бьякуя — жертва, остальные дают алиби на суде.
SUSPECTS = [
    ("Хаджиме", "hajime.png"),
    ("Нагито", "nagito.png"),
    ("Тиаки", "chiaki.png"),
    ("Бьякуя", "byakuya.png"),
    ("Терутеру", "teruteru.png"),
    ("Махиру", "mahiru.png"),
    ("Пэко", "peko.png"),
    ("Фуюхико", "fuyuhiko.png"),
    ("Хиёко", "hiyoko.png"),
    ("Микан", "mikan.png"),
    ("Ибуки", "ibuki.png"),
    ("Акане", "akane.png"),
    ("Кадзуити", "kazuichi.png"),
    ("Гандам", "gundham.png"),
    ("Сония", "sonia.png"),
    ("Нэкомару", "nekomaru.png"),
]

# По одной улике на каждого. Улика 5 и улика 6 указывают на Терутеру.
CLUES = [
    "У входа свежие следы песка. Хаджиме говорит, что не выходил из зала после ужина.",
    "Нагито держал список опасных предметов ещё до затемнения. Он слишком много знал.",
    "Планшет Тиаки записал: в 20:10 свет мигнул дважды, а не один раз.",
    "Часы Бьякуи разбиты в 20:15. Именно тогда он собирал опасные вещи у всех.",
    "На фартуке Терутеру соус и метка от кухонного ножа. Он готовил ужин.",
    "Фото Махиру за две минуты до затемнения: Терутеру стоит у щитка, не у плиты.",
    "Пэко призналась, что нож из кухни пропал, но её легенда не объясняет соус.",
    "Фуюхико просил стеречь кухню, но сам не подходил к столу во время ужина.",
    "Бантик Хиёко нашли под столом. Он упал, когда все вскочили после темноты.",
    "Из аптечки Микан исчезло снотворное. Она считала его ещё до ужина.",
    "Струна гитары Ибуки лежит у щитка. Она играла, но не трогала проводку.",
    "Крупный след Акане под столом остался, когда она бежала к выходу.",
    "Из ящика Кадзуити пропала отвёртка. Он чинил вентиль, не щиток.",
    "Гандам уверяет, что зверьки прятались под столом вместе с ним.",
    "Сония просила убрать опасное, но не просила никого выключать свет.",
    "Кран в умывальне сломан: Нэкомару задел его, когда тренировался.",
]

# Вопрос и ответ для каждого подозреваемого.
QUESTIONS = [
    ("Я видел следы у входа. Ты точно не выходил?",
     "Нет. Я проверил дверь и сразу вернулся — свет ещё горел."),
    ("Откуда у тебя список опасных предметов?",
     "Бьякуя просил записать, кто что сдал. Я всего лишь вёл список."),
    ("Твоя запись о двух миганиях света — правда?",
     "Да. Я записала всё, как ты и просил, даже если это покажется странным."),
    ("Бьякуя не ответит. Остались часы и список.",
     "На часах 20:15. Это время смерти, а не начало ужина."),
    ("Ты уверяешь, что всё время готовил суп?",
     "Конечно! Я... я только на секунду подошёл проверить щиток."),
    ("Твоя фотография сделана за минуту до темноты?",
     "Да. На ней Терутеру у щитка. Я не решилась сказать при всех."),
    ("Пропавший нож был твоим?",
     "Я следила за Фуюхико. После ужина нож я не трогала."),
    ("Ты просил Пэко стеречь кухню?",
     "Да. Я злился и хотел safety, но сам не трогал ножи."),
    ("Твой бантик нашли под столом.",
     "Он упал, когда погас свет. Я даже не успела испугаться!"),
    ("Из аптечки исчезло снотворное?",
     "Я пересчитывала его ещё до ужина. Я не брала."),
    ("Струна гитары найдена у щитка.",
     "Я порвала её, когда играла. Просто играла!"),
    ("Крупный след под столом — твой?",
     "Да. Я побежала к выходу, когда стало темно."),
    ("Отвёртка пропала из твоего ящика?",
     "Я чинил вентиль. Отвёртка вернулась, честно."),
    ("Твои зверьки были под столом?",
     "Они укрылись там от шума. Я не поверил бы, что кто-то посмеет..."),
    ("Ты просила Бьякуя собрать опасное?",
     "Да, ради безопасности. Но я не просила выключать свет."),
    ("Кран в умывальне сломан.",
     "Я задел его на тренировке. Вода — и больше ничего."),
]

# В суде участвуют все, кроме убитого Бьякуи. Терутеру — четвёртый в списке.
TRIAL_ORDER = [0, 1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15]
ALIBIS = {
    0: "Я осматривал вход и вернулся до того, как погас свет. Следы — от песка.",
    1: "Я вёл список сданных предметов. Имена совпадают — я просто выполнял просьбу.",
    2: "Я записала два мигания света. Если бы я вышла, запись прервалась бы.",
    4: "Я всё время мешал суп на кухне и не подходил к щитку. Соус — от ужина.",
    5: "Я снимала ужин и видела Терутеру у щитка. Я не выходила.",
    6: "Нож я не брала. Я следила за Фуюхико и за дверью.",
    7: "Я просил Пэко не пускать всех к опасному. Я не подходил к столу.",
    8: "Я сидела рядом и только ахнула, когда погасло. Бантик упал случайно.",
    9: "Я считала аптечку. Снотворного не хватало ещё до ужина.",
    10: "Я играла на гитаре. Струна порвалась, но я не трогала проводку.",
    11: "Я бегала к выходу, когда погасло. След — от бега, не от драки.",
    12: "Отвёртка была у вентиля. Я чинил трубу, а не щиток.",
    13: "Мои питомцы прятались под столом. Я был с ними, пока не стало темно.",
    14: "Я просила убрать опасное ради безопасности. Свет я не выключала.",
    15: "Я сломал кран на тренировке. Это не имеет отношения к щитку.",
}

# Состояние главы. Обнуляется в начале каждого прохождения.
asked_chiaki = 0
asked_mahiru = 0
asked_fuyuhiko = 0
asked_gundham = 0
found = [False] * 16
trial_picks = [None] * 15
suspect_pos = 0
trial_pos = 0


def reset_state():
    global asked_chiaki, asked_mahiru, asked_fuyuhiko, asked_gundham
    global found, trial_picks, suspect_pos, trial_pos
    asked_chiaki = 0
    asked_mahiru = 0
    asked_fuyuhiko = 0
    asked_gundham = 0
    found = [False] * 16
    trial_picks = [None] * 15
    suspect_pos = 0
    trial_pos = 0


def say_scene(name, text, buttons=("Дальше",), hero="hajime.png", hero2="",
              background="hall.png", sound=""):
    # Маленькая сцена: файлы и кнопки задаются здесь, а реплики — в функциях ниже.
    return scene(
        background=background, hero=hero, hero2=hero2, sound=sound,
        name=name, text=text, buttons=list(buttons)
    )


def start():
    # Хаджиме просыпается на пляже. Второго героя нет, поэтому сначала он один.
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


# Первый вариант развилки: игрок оттолкнул Нагито.
def push():
    say_scene(
        "Нагито",
        "Ха-ха... Всё хорошо. Для обычного человека это не удивительная реакция. Я не в обиде.",
        buttons=("Дальше",), hero2="nagito.png", background="beach.png",
        sound="echo.wav"
    )


# Второй вариант: разговор о том, как они оказались на острове.
def talk_1():
    say_scene(
        "Хаджиме",
        "Погоди... Где мы? Я ведь шёл на вступительную церемонию в Академию Пик Надежды...",
        hero2="nagito.png", background="beach.png"
    )


def talk_2():
    say_scene(
        "Нагито",
        "И я не помню, как здесь оказался. Очнулся на песке и увидел тебя. Кажется, это остров Джебервок.",
        hero2="nagito.png", background="beach.png"
    )


def talk_3():
    say_scene(
        "Хаджиме",
        "Остров? Но я помню только, как подходил к академии... а потом — темнота. Как мы тут оказались?",
        hero2="nagito.png", background="beach.png"
    )


def talk_4():
    say_scene(
        "Нагито",
        "Не знаю. Я плыл на корабле к острову, а очнулся уже на берегу. Может, это особое испытание Академии?",
        hero2="nagito.png", background="beach.png"
    )


def talk_5():
    say_scene(
        "Хаджиме",
        "Испытание? Посреди пляжа и пальм? Слишком странно даже для Пик Надежды. И ты кто вообще?",
        hero2="nagito.png", background="beach.png"
    )


def talk_6():
    say_scene(
        "Нагито",
        "Ха-ха, прости. Я Нагито Комаэда, класс 77-Б. Я всего лишь Счастливчик — выиграл место в лотерею.",
        hero2="nagito.png", background="beach.png"
    )


def talk_7():
    say_scene(
        "Хаджиме",
        "Счастливчик по лотерее? И ты правда думаешь, что нас привезли сюда ради испытания?",
        hero2="nagito.png", background="beach.png"
    )


def talk_8():
    say_scene(
        "Нагито",
        "Кто знает... Может, это и есть надежда. Или удача свела нас не просто так. Давай поищем остальных.",
        hero2="nagito.png", background="beach.png", sound="call.wav"
    )


def talk_9():
    say_scene(
        "Хаджиме",
        "Ладно, Счастливчик. Пойдём осмотрим остров. Только без глупостей.",
        hero2="nagito.png", background="beach.png", sound="song.wav"
    )


# Утренние разговоры с другими учениками. Выбор влияет на их слова на суде.
def intro_chiaki():
    global asked_chiaki
    answer = say_scene(
        "Тиаки",
        "Хаджиме, остров будто ждёт от нас чего-то. Спросишь, что я записала?",
        buttons=("Спросить", "Промолчать"), hero2="chiaki.png",
        background="beach.png"
    )
    if answer == 1:
        asked_chiaki = 1
        say_scene(
            "Тиаки",
            "Я вела запись с самого утра. Если станет плохо, она поможет.",
            hero2="chiaki.png", background="beach.png"
        )
    else:
        say_scene(
            "Тиаки", "Она пожала плечами и отошла к пальмам.",
            hero2="chiaki.png", background="beach.png"
        )


def intro_mahiru():
    global asked_mahiru
    answer = say_scene(
        "Махиру",
        "У меня осталось три кадра. Снимать всех или беречь плёнку?",
        buttons=("Снимать", "Беречь"), hero2="mahiru.png",
        background="beach.png"
    )
    if answer == 1:
        asked_mahiru = 1
        say_scene(
            "Махиру",
            "Хорошо. Я сниму всё, даже если кто-то не захочет.",
            hero2="mahiru.png", background="beach.png"
        )
    else:
        say_scene(
            "Махиру", "Я убрала фотоаппарат. Может, зря...",
            hero2="mahiru.png", background="beach.png"
        )


def intro_fuyuhiko():
    global asked_fuyuhiko
    answer = say_scene(
        "Фуюхико",
        "Эй, Хаджиме. Если начнутся неприятности, ты встанешь со мной или с Нагито?",
        buttons=("С тобой", "С Нагито"), hero2="fuyuhiko.png",
        background="beach.png"
    )
    if answer == 1:
        asked_fuyuhiko = 1
        say_scene(
            "Фуюхико", "Хм. Неплохо. Я помню, кто был рядом.",
            hero2="fuyuhiko.png", background="beach.png"
        )
    else:
        say_scene(
            "Фуюхико", "Ладно. Нагито тоже ничего, пока не началось.",
            hero2="fuyuhiko.png", background="beach.png"
        )


def intro_gundham():
    global asked_gundham
    answer = say_scene(
        "Гандам",
        "Мои четыре тёмных демона чувствуют беду. Слушаешь меня или нет?",
        buttons=("Слушаю", "Не сейчас"), hero2="gundham.png",
        background="beach.png"
    )
    if answer == 1:
        asked_gundham = 1
        say_scene(
            "Гандам",
            "Тогда запомни: беда придёт из темноты, не от солнца.",
            hero2="gundham.png", background="beach.png"
        )
    else:
        say_scene(
            "Гандам", "Ты пожалеешь, что не выслушал зверей.",
            hero2="gundham.png", background="beach.png"
        )


# Монокума даёт мотив, и все расходятся по делам.
def monokuma_call():
    say_scene(
        "Монокума",
        "Внимание! До заката кто-то должен умереть. Без убийства я казню всех — а я очень злой!",
        buttons=("Ясно",), hero="monokuma.png", background="island.png",
        sound="echo.wav"
    )


def dispersal():
    say_scene(
        "Хаджиме",
        "Все разошлись по делам: кто на кухню, кто к генератору, кто за хранилище ключей.",
        background="island.png"
    )


# Вечер в заброшенном деревянном здании.
def party():
    say_scene(
        "Бьякуя",
        "Я забрал у всех ножи, верёвки и лекарства. Вечер должен быть безопасным.",
        buttons=("Ужин",), hero="byakuya.png", hero2="teruteru.png",
        background="hall.png"
    )
    say_scene(
        "Хаджиме",
        "Все сели за стол. Терутеру внёс кастрюлю, пахло пряностями. Бьякуя сверил список.",
        buttons=("Есть",), hero2="teruteru.png", background="hall.png"
    )


def blackout():
    say_scene(
        "Хаджиме",
        "Свет погас! В темноте — скрежет стула. Под столом торчала чья-то нога.",
        buttons=("Осмотреть",), background="hall_dark.png", sound="echo.wav"
    )
    say_scene(
        "Хаджиме",
        "Бьякуя Тогами мёртв. Часы остановились на 20:15. Кто-то выключил свет.",
        buttons=("Искать улики",), hero2="byakuya.png", background="hall.png"
    )


# Осмотр 16 улик и расспросы подозреваемых.
def investigate():
    global found
    next_index = -1
    for i in range(len(found)):
        if not found[i]:
            next_index = i
            break
    if next_index == -1:
        say_scene(
            "Хаджиме", "Улик достаточно. Пора на суд.",
            buttons=("На суд",), background="hall.png"
        )
        trial()
        return

    index = next_index
    name, sprite = SUSPECTS[index]
    answer = say_scene(
        "Улика " + str(index + 1), CLUES[index],
        buttons=("Распросить", "Дальше"), hero2=sprite, background="hall.png"
    )
    found[index] = True
    if answer == 1:
        choose_suspect(index)
    investigate()


def choose_suspect(start_index):
    # Кнопкой «Дальше» перебираем подозреваемых, «Распросить» открывает диалог.
    global suspect_pos
    suspect_pos = start_index
    while True:
        name, sprite = SUSPECTS[suspect_pos]
        answer = say_scene(
            "Хаджиме",
            "Кого расспросить? Сейчас: " + name + ". Всего 16 человек.",
            buttons=("Распросить", "Дальше"), hero2=sprite,
            background="hall.png"
        )
        if answer == 1:
            interrogate(suspect_pos)
            return
        suspect_pos = (suspect_pos + 1) % len(SUSPECTS)


def interrogate(index):
    name, sprite = SUSPECTS[index]
    question, reply = QUESTIONS[index]
    answer = say_scene(
        name, question, buttons=("Спросить", "Дальше"),
        hero2=sprite, background="hall.png"
    )
    if answer == 1:
        say_scene(
            name, reply, buttons=("К улике",), hero2=sprite,
            background="hall.png"
        )


# Суд: сначала улика, потом алиби и ответ «Неверно» или «Верно».
def alibi(index):
    if index == 2 and asked_chiaki:
        return "Ты просил запись — я зафиксировала два мигания и всё время была рядом."
    if index == 5 and asked_mahiru:
        return "Я снимала, как ты просил, и видела Терутеру у щитка. Я не выходила."
    if index == 7 and asked_fuyuhiko:
        return "Ты был рядом, когда я просил Пэко стеречь кухню. Я не трогал ножи."
    if index == 13 and asked_gundham:
        return "Ты слушал моих демонов — они были под столом со мной, пока не погасло."
    return ALIBIS[index]


def trial():
    global trial_pos
    trial_pos = 0
    while trial_pos < len(TRIAL_ORDER):
        index = TRIAL_ORDER[trial_pos]
        name, sprite = SUSPECTS[index]
        say_scene(
            "Улика " + str(index + 1), CLUES[index],
            buttons=("К алиби",), hero2=sprite, background="hall.png"
        )
        if index == 4:
            # Перед алиби Терутеру показываем фото Махиру: на нём видно,
            # что Терутеру стоял у щитка, а не у плиты.
            say_scene(
                "Улика 6", CLUES[5],
                buttons=("Сравнить",), hero2="mahiru.png", background="hall.png"
            )
            say_scene(
                "Хаджиме",
                "На фото Терутеру у щитка, а не у плиты. Его алиби — ложь!",
                buttons=("К алиби",), background="hall.png"
            )
        answer = say_scene(
            name, alibi(index), buttons=("Неверно", "Верно"),
            hero2=sprite, background="hall.png", sound="echo.wav"
        )
        trial_picks[trial_pos] = answer
        trial_pos += 1
    verdict()


def verdict():
    global trial_picks, trial_pos
    wrong = [i for i, answer in enumerate(trial_picks) if answer == 1]
    teruteru_pos = TRIAL_ORDER.index(4)
    if wrong == [teruteru_pos]:
        say_scene(
            "Монокума", "Вердикт верный! Убийца — Терутеру Ханамура!",
            buttons=("Казнь",), hero="monokuma.png", background="island.png",
            sound="song.wav"
        )
        # После верного приговора запускаем анимацию казни.
        execution()
        say_scene(
            "Хаджиме",
            "Терутеру выманил Бьякуя к щитку, выключил свет и забрал нож. Казнь окончена.",
            buttons=("Начать заново",), background="island.png"
        )
    else:
        say_scene(
            "Монокума", "Неверно! Ты обвинил не того. Садись и думай снова!",
            buttons=("Суд заново",), hero="monokuma.png",
            background="island.png", sound="echo.wav"
        )
        trial_picks = [None] * 15
        trial_pos = 0
        trial()


# Каждый круг — новое прохождение.
while True:
    reset_state()
    start()
    choice = nagito_asks()
    # Если игрок оттолкнул Нагито — сразу идём дальше, иначе слушаем его историю.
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

    intro_chiaki()
    intro_mahiru()
    intro_fuyuhiko()
    intro_gundham()
    monokuma_call()
    dispersal()
    party()
    blackout()
    investigate()

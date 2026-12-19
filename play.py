"""Запуск и обновление игры. Чтобы читать сюжет, открой story.py."""
import os
import runpy
import sys
import traceback
import pygame

os.chdir(os.path.dirname(os.path.abspath(__file__)))
# После F5 всегда читаем свежий код с диска.
sys.dont_write_bytecode = True
sys.pycache_prefix = os.path.abspath(".venv/unused_cache")


def show_error(error):
    # Если в сюжете опечатка, даём время исправить её без закрытия игры.
    pygame.init()
    window = pygame.display.set_mode((960, 570))
    font = pygame.font.SysFont("arial,dejavusans", 21)
    frame = traceback.extract_tb(error.__traceback__)[-1]
    file = frame.filename
    line = frame.lineno
    if isinstance(error, SyntaxError):
        file = error.filename or file
        line = error.lineno
    messages = [
        "Игра на паузе. Покажи агенту это сообщение.",
        os.path.basename(file) + "  •  строка " + str(line),
        type(error).__name__,
        str(error)[:72], str(error)[72:144],
        "Когда ошибка исправлена, нажми F5 в этом окне."
    ]
    window.fill("#131731")
    for i, message in enumerate(messages):
        window.blit(font.render(message, True, "#ccfff3"), (40, 85 + 53 * i))
    pygame.display.flip()
    while True:
        event = pygame.event.wait()
        if event.type == pygame.QUIT:
            pygame.quit()
            raise SystemExit
        if event.type == pygame.KEYDOWN and event.key == pygame.K_F5:
            return


while True:
    # Забываем старую версию экрана и заново читаем историю.
    sys.modules.pop("screen", None)
    try:
        runpy.run_path("story.py", run_name="game")
        break
    except InterruptedError:
        # Так screen.py просит начать игру заново после F5.
        continue
    except Exception as error:
        traceback.print_exc()
        show_error(error)

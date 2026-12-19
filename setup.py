"""Проверяем Pygame и один раз сохраняем стартовую версию."""
from pathlib import Path
import os
import shutil
import subprocess
import pygame

root = Path(__file__).resolve().parent
os.chdir(root)
program = shutil.which("git") or str(root / "runtime/git/cmd/git.exe")


def git(*args):
    subprocess.run([program, *args], check=True)


print("Pygame", pygame.version.ver)
git("--version")
if not Path(".git").exists():
    git("init")
    git("config", "--local", "user.name", "Signal")
    git("config", "--local", "user.email", "signal@example.invalid")
    git("config", "--local", "core.autocrlf", "false")

# Повторный запуск не сохраняет незаконченные правки.
head = subprocess.run([program, "rev-parse", "--verify", "--quiet", "HEAD"])
if head.returncode == 1:
    git("add", "--", "story.py", "screen.py", "play.py", "setup.py",
        "README.txt", "START.bat", "requirements.txt", ".gitignore",
        "AGENTS.md", "DECISIONS.md", "STYLE.md", "THIRD_PARTY.txt",
        "images", "sounds")
    git("commit", "-m", "Начало игры")
else:
    head.check_returncode()

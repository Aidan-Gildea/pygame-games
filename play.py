"""Pick a game from a menu and run it.

    python play.py              # menu
    python play.py RunnerGame   # run one game directly

Each game runs from its own folder, so its images and sounds load the same way
they do when you press Run in PyCharm.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))

GAMES = [
    ("RunnerGame", "game.py", "wall jumper (hold SPACE to jump, dodge the falling trees)"),
    ("spaceGameAttempt2", "game.py", "two-player space duel (red: arrow keys, blue: WASD)"),
    ("spaceShooter", "game.py", "space shooter (arrow keys move, SPACE fires)"),
    ("DiceProject", "game.py", "dice roller (type Yes in the terminal)"),
    ("Platformer", "game.py", "platformer start (left/right arrows)"),
    ("ballBlaster", "game.py", "ball blaster start (draws an obstacle)"),
    ("animation", "game.py", "running animation"),
    ("BallProject", "sim.py", "bouncing ball"),
    ("robotProject", "game.py", "waving robots"),
    ("classesPractice", "game.py", "robot drawn from a class (stop with Ctrl+C)"),
]


def run(name):
    for folder, script, _ in GAMES:
        if folder.lower() == name.lower():
            cwd = os.path.join(HERE, "games", folder)
            return subprocess.call([sys.executable, script], cwd=cwd)
    sys.exit(f"No game called {name!r}. Run 'python play.py' to see the list.")


def main():
    if len(sys.argv) > 1:
        sys.exit(run(sys.argv[1]))
    for i, (folder, _, about) in enumerate(GAMES, 1):
        print(f"{i:2}. {folder:18} {about}")
    choice = input("Pick a number: ").strip()
    if not choice.isdigit() or not 1 <= int(choice) <= len(GAMES):
        sys.exit("Not a number on the list.")
    sys.exit(run(GAMES[int(choice) - 1][0]))


if __name__ == "__main__":
    main()

# pygame-games

Games I made in Python with pygame-ce.

## RunnerGame

<img src="media/RunnerGame.gif" width="300" alt="RunnerGame: a climber jumps between two walls while trees fall">

Hold SPACE to jump to the other wall. Hold it longer to jump higher. Dodge the falling trees, and don't go off the top or bottom of the screen.

## spaceGameAttempt2

<img src="media/spaceGameAttempt2.gif" width="640" alt="spaceGameAttempt2: two ships fight while asteroids break apart">

Two players on one keyboard. Red uses the arrow keys and blue uses WASD. Up thrusts, down fires, left and right turn. Asteroids break into smaller pieces when shot. SPACE starts a new round.

## Run them

```
pip install -r requirements.txt
python play.py
```

`play.py` lists the games and runs the one you pick, or run one by name with `python play.py RunnerGame`. You can also run a game from its own folder, for example `cd games/RunnerGame` and then `python game.py`.

Install `pygame-ce`, not `pygame`. The code uses `get_frect`, which only pygame-ce has.

## All of them

| Folder | What it is | Controls |
|---|---|---|
| RunnerGame | wall jumper | SPACE |
| spaceGameAttempt2 | two-player space duel | arrows and WASD, SPACE for a new round |
| spaceShooter | space shooter (meteors don't collide with anything yet) | arrows, SPACE fires |
| DiceProject | rolls two dice | type Yes in the terminal |
| Platformer | start of a platformer (a square that slides, no gravity yet) | left and right arrows |
| ballBlaster | start of a game (draws one obstacle) | none |
| animation | running character over a scrolling background | none |
| BallProject | bouncing ball with random gravity | none |
| robotProject | three waving robots | none |
| classesPractice | robot drawn from a class (no event loop, so stop it with Ctrl+C) | none |

## Credits

Music in spaceGameAttempt2 is "Dragon Castle" by [Makai Symphony](https://www.youtube.com/channel/UC8cn3OdeqYhyhNUyrMxOQKQ), licensed [CC BY-NC 3.0](https://creativecommons.org/licenses/by-nc/3.0/). Music powered by [BreakingCopyright](https://youtu.be/9gBTKiVqprE).

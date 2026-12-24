# LED Soccer

A soccer game on a small field of lights, in the style of the LED handhelds of
the late 1970s. Take the ball past the defenders, send the goalkeeper the
wrong way, and shoot. Then keep your own goal. You can play it entirely by
ear. Sighted players get a pitch made of lights. Both play the same game by
the same rules.

## Start

On Windows, download the installer from the [latest
release](https://github.com/krperry/led-soccer/releases/latest) and run it.
You do not need Python or an administrator password. The installer is not
signed, so Windows may warn about it.

To run from the source code instead, install [uv](https://docs.astral.sh/uv/)
and use:

    uv run main.py

It speaks through JAWS, NVDA or another running screen reader, and uses
Windows speech if there is none.

New to the game? Open Practice, then Learn the sounds.
[ACCESSIBILITY.md](ACCESSIBILITY.md) teaches the whole game by ear.

## How to play

1. Press the Space bar to start your attack. The game says whether you attack
   to the right or to the left.
2. Move with the arrow keys, around the defenders.
3. Hold the Space bar to shoot. Choose a part of the goal with Up or Down
   Arrow, and let go on the note with a bell in it, or on the marked light.
4. When the computer attacks, you are the goalkeeper. Move with Up and Down
   Arrow to where the ball will go.

## Keys

| Key | What it does |
|---|---|
| Arrows | Move. Hold one to keep moving. |
| Space bar | Start. Hold it to shoot, and let go to kick. Tap it to push the ball ahead. |
| Up and Down Arrow, while you hold Space | Aim higher or lower |
| X | Aim at the next part of the goal |
| P | Take a loose ball beside you |
| S | Score |
| T | Half, time left, and seconds left for this attack |
| G | The goal, the goalkeeper and your aim, with the sound of the goal |
| D | Where the defenders are |
| L | Where you and the ball are |
| K | Numbers of this game |
| Backspace | The last message again |
| F1 | What to do now. Press it again for the full help page. |
| Escape | Stop the game and open the game menu |

The question keys never change the game.

## Rules

- The pitch has 11 columns and 7 rows. Row 1 is at the bottom. The goals are
  past the ends, in rows 3, 4 and 5: the low, middle and high part.
- Two halves of 3 minutes. The clock runs only during attacks. The sides
  change ends at half time.
- The sides attack in turn, for at most 30 seconds. The last 5 tick. You start
  in the center circle after a goal and at the start of a half, and else in
  your own half.
- A goal is worth 1. A shot that is on its way when the time ends still
  counts.

### Shooting

- The meter has 10 lights. Harder shots are faster. Light 8 is the hardest
  that stays under the bar. With 9 or 10 the ball goes over the goal.
- A weak shot goes only so far: about one and a half squares for each light.
  Then the ball lies free.
- The ball flies in a straight line to the part you aim at. If a defender
  stands on the line, the shot is blocked.
- The goalkeeper follows you, but sometimes wanders. After the kick it needs a
  moment to react, then moves one part at a time. If it gets to the right part
  first, it saves.
- There is no luck in any kick. The same kick with everyone in the same place
  always ends the same way.

### Defenders

- A defender beside you warns, then takes the ball. Step away in time and it
  stumbles for a moment.
- Tap the Space bar to push the ball 3 squares, the way you last moved.
  Without the ball you run faster. Run onto the ball to have it again, or
  press P beside it.
- A defender who gets to a loose ball takes it.
- A ball that you push over a line is lost. A blocked shot that goes over a
  line is your kick-in from there.
- Within 2 squares of the goal line, the goalkeeper comes out: four chirps,
  and half a second later it takes the ball, unless you shoot or get away.
  From 3 squares away you have time.

| Difficulty | A defender steps every | Warning before a tackle | The goalkeeper reacts in |
|---|---|---|---|
| Easy | 0.8 seconds | 0.65 seconds | 0.45 seconds |
| Standard | 0.6 seconds | 0.5 seconds | 0.36 seconds |
| Challenging | 0.45 seconds | 0.38 seconds | 0.26 seconds |

### Keeping goal

You hear when the computer is about to shoot, but not where. The kick tells
the part of the goal. Then you have about half a second. Start in the middle:
from there, each part is one step away.

### Penalties

A tied game goes to penalties, unless you choose otherwise. Each side has five
kicks from 3 squares away, and then one more each until one side is ahead. In
a penalty the arrows only aim.

## Kinds of games

- **Play the computer:** you are Home, against two defenders. When the
  computer attacks, you keep goal. Settings can have its attacks played in a
  moment instead.
- **Easy game:** the same, easy.
- **Challenge the computer:** three quick defenders and a quick goalkeeper.
- **Two players:** two people take turns to attack at the keyboard. The
  computer's defenders and goalkeeper play for the other side. Both sides'
  first attacks meet the same defense, and so on, so it is fair.
- **Penalty shootout:** only penalties, against the computer.
- **Custom game:** choose the difficulty, players, defenders, length, and what
  happens in a tie.
- **Practice:** penalties, an empty pitch, one defender standing still, moving
  defenders, and keeping goal. There are no clocks. Moving defenders use the
  difficulty of the custom game.

## Settings

The game remembers your choices and high scores in `%APPDATA%\LED Soccer`.

- Sounds for blind players: on or off. When off, a game has only the arcade
  sounds and no speech.
- Announcements: full, short or off
- Speakers: stereo or mono. Mono replaces left and right with ticks that you
  can count.
- The computer's attacks: you keep goal, or quick, where you only hear how it
  ended
- Sound delay: makes up for wireless headphones when you shoot
- Volumes: a master volume and one for each kind of sound. Each can be turned
  off.
- Display: brightness, high contrast, full screen. The window can be any size.
- Opening announcement: on, off, or play it now
- Try the sound device again: if it did not open at the start
- Restore the default settings: asks first

Settings change what you hear and see. They never make the game easier. Your
screen reader sets the volume of the speech.

## Menus

Use Up and Down Arrow or Tab, then Enter or Right Arrow. Left Arrow or Escape
goes back. The mouse also works, but is never needed. Leaving the window stops
the game. When you go on, three ticks count you in.

## Opening announcement

An announcer welcomes you each time the game starts. Any key skips it, and it
can be turned off or played again in Settings. The words are in
`assets/announcement.txt`. This makes `assets/welcome.wav` from them:

    uv run make_announcement.py

That uses Windows speech. To use a better voice, record the words and the last
line as two 16-bit WAV files:

    uv run make_announcement.py --voice words.wav --call shout.wav

The other sounds in it are made by `sounds.py`. There is no music. If the file
is missing, the game's own speech welcomes you.

## Build the Windows installer

    pwsh -File build.ps1

This compiles the game with PyInstaller, runs a self-test on the result and
makes `dist/LEDSoccerSetup-<version>.exe` with Inno Setup 6. The installer
needs no administrator password, and players do not need Python. If Inno Setup
is not in `C:\tools\Inno Setup 6`, change the path in `build.ps1`.

The game is made for Windows. The rules, sounds and picture should also work
on Linux and macOS, but that has not been tried.

## Make a release

1. Set the new version in `main.py` and `pyproject.toml`.
2. Add a part for it to the top of `CHANGELOG.md`.
3. Commit and push to `main`.
4. Run `pwsh -File release.ps1`.

This runs the tests, builds the installer, and publishes it on GitHub with the
changelog's part as the notes. You need the [GitHub command
line](https://cli.github.com/).

## Files

- `game.py`: the rules, with no sound, picture or keys

- `engine.py`: the steady clock under the rules
- `main.py`: this game's keys, words and use of sounds
- `shell.py`: menus, speech, settings and the window
- `sounds.py` and `waves.py`: every sound, made from arithmetic
- `picture.py` and `panel.py`: the drawing
- `make_announcement.py`, `make_icon.py` and `make_help.py`: make the files in
  `assets`
- `tests/`: run with `uv run pytest`

More to read: [ARCHITECTURE.md](ARCHITECTURE.md), [RESEARCH.md](RESEARCH.md),
[TESTING.md](TESTING.md), [CHECKLIST.md](CHECKLIST.md),
[CHANGELOG.md](CHANGELOG.md) and [ANNOUNCEMENT.md](ANNOUNCEMENT.md).

## License and credits

LED Soccer is open source under the [MIT License](LICENSE). It is by Ken Perry
and builds on [LED Baseball](https://github.com/krperry/led-baseball) and [LED
Football](https://github.com/krperry/mattal-football).

The installer also contains Python, pygame-ce (LGPL), numpy,
accessible_output2 and other libraries under their own licenses. Their texts
are in the `licenses` folder where the game is installed.

This is a new game in the style of the late 1970s. It is not connected with
Mattel or any other maker, and contains no part of their programs, manuals or
artwork.
